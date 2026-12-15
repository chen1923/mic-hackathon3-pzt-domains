"""Figure 1 and the two-page summary (summary/summary.docx). Figure 2 comes from creep.py.

Run: python summary_doc.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

from load import PROCESSED, ROOT
from model import Case, switching_frame

FIG1 = ROOT / "figures" / "summary_maps.png"
FIG2 = ROOT / "figures" / "hh_wall_displacement.png"
OUT = ROOT / "summary" / "summary.docx"


def figure_maps():
    c, z = Case("HH"), np.load(PROCESSED / "model_grain.npz")
    n = len(c.bias)
    plt.rcParams.update({"font.family": "Arial", "font.size": 11})
    panels = [("Measured", np.where(c.cls == 1, c.k, np.where(c.cls == 2, n, -1))),
              ("Uniform field", switching_frame(z["HH_uni"], n)),
              ("Field per grain", switching_frame(z["HH_grn"], n))]
    fig, ax = plt.subplots(1, 3, figsize=(8.6, 3.5), layout="constrained", sharey=True)
    ext = [0, c.gb.shape[1] * c.px / 1000, 0, c.gb.shape[0] * c.px / 1000]
    kw = dict(origin="lower", extent=ext, interpolation="nearest")
    for a, (t, k) in zip(ax, panels):
        k = np.where(c.eligible, k, -1)
        bg = np.where(c.gb, 2, np.where(k < 0, 0, np.where(k >= n, 1, np.nan)))
        a.imshow(bg, cmap=ListedColormap(["#e6e6e6", "#000000", "#d62728"]), vmin=0, vmax=2, **kw)
        im = a.imshow(np.where((k > 0) & (k < n), c.bias[np.clip(k, 0, n - 1)], np.nan), cmap="viridis",
                      vmin=c.bias.min(), vmax=c.bias.max(), **kw)
        a.set(title=t, xlabel="x (µm)")
    ax[0].set_ylabel("y (µm)")
    fig.colorbar(im, ax=ax, label="Switching bias (V)", shrink=0.8)
    fig.legend(handles=[Patch(color="#e6e6e6", label="Favored at start or unclear"),
                        Patch(color="#000000", label="Not switched"),
                        Patch(color="#d62728", label="Grain boundary")],
               loc="outside lower center", ncol=3, frameon=False)
    fig.savefig(FIG1, dpi=220)
    plt.close(fig)


def add(par, text):
    """*italic*, **bold**, _{subscript}, [[to fill in]]."""
    import re
    for part in re.split(r"(\*\*.+?\*\*|\*.+?\*|_\{.+?\}|\[\[.+?\]\])", text):
        if part.startswith("**"):
            par.add_run(part[2:-2]).bold = True
        elif part.startswith("*"):
            par.add_run(part[1:-1]).italic = True
        elif part.startswith("_{"):
            par.add_run(part[2:-1]).font.subscript = True
        elif part.startswith("[["):
            par.add_run(part[1:-1]).font.highlight_color = WD_COLOR_INDEX.YELLOW
        elif part:
            par.add_run(part)
    return par


def document():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.75)
    for name, size, before, after in (("Normal", 11, 0, 5), ("Title", 17, 0, 3), ("Heading 1", 12.5, 7, 2), ("Caption", 9.5, 2, 6)):
        st = d.styles[name]
        st.font.name, st.font.size, st.font.color.rgb = "Arial", Pt(size), RGBColor(0, 0, 0)
        st.font.bold, st.font.italic = name in ("Title", "Heading 1"), False
        rf = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in list(rf.attrib):
            if "Theme" in a:
                del rf.attrib[a]
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(a), "Arial")
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(before), Pt(after)
        st.paragraph_format.line_spacing = 1.0
    for b in d.styles["Title"].element.findall(".//" + qn("w:pBdr")):
        b.getparent().remove(b)

    def p(text, style=None):
        return add(d.add_paragraph(style=style), text)

    def picture(path, caption, alt, width=6.6):
        q = d.add_paragraph()
        q.alignment, q.paragraph_format.keep_with_next, q.paragraph_format.space_after = WD_ALIGN_PARAGRAPH.CENTER, True, Pt(0)
        shape = q.add_run().add_picture(str(path), width=Inches(width))
        shape._inline.docPr.set("descr", alt)
        p(caption, "Caption")

    p("Ferroelectric switching in PZT ceramics: growth at grain-dependent rates, limited by pinning", "Title")
    p("Microscopy Hackathon 3, challenge 2.1. [[Name]], The Ohio State University. "
      "Code: github.com/chen1923/mic-hackathon3-pzt-domains. Video: [[link]]")

    p("Question and answer", "Heading 1")
    p("What decides where and when a ferroelectric domain switches in a PZT ceramic under an AFM tip? In these PFM series, "
      "domains switch by growth from domains that already exist. Growth is faster in some grains than in others, and it depends on "
      "the bias history as well as on the bias. A phase-field model that starts from the first measured image reproduces the "
      "differences between grains when each grain has its own effective field. It does not reproduce the continued motion after the bias is lowered.")

    p("Measurements", "Heading 1")
    p("We used series HH (10 µm, 39 frames, 1 to 11.5 V with steps back down) and, as a second area, the first 11 frames of "
      "series CC (4 µm, 0 to 5 V). Frames were aligned by topography, and each pixel was fitted with one switching step. "
      "“Favored” is the polarization sign that grows under positive bias.")
    p("**Switching is growth.** In HH, 98.9% of the newly switched area touches area that was already favored one frame earlier "
      "(15% if the same patches are placed at random). In CC the share is 98.1% (33% at random). Pixels farther from the initial "
      "walls switch at higher bias (rank correlation +0.46 in HH, +0.48 in CC).")
    p("**Bias alone does not set the wall speed.** Walls advance 5 to 20 nm per frame on average (one frame takes about 6 minutes). When the same bias is "
      "applied again, the last visit gives about half the speed of the first (median ratio 0.53, 13 bias values). "
      "The likely reason is that weakly pinned wall segments move first. Even so, walls still advance 7.9 nm per frame when the bias is "
      "below its earlier maximum (frames 22 to 31), against a noise floor of 0.04 nm (Fig. 2). In total, 37% of the switched "
      "area switches without a new maximum in bias.")
    p("**Part of the switching may change strain.** Around the frame in which pixels switch, the surface rises by 0.2 to 0.3 nm per frame "
      "against unswitched neighbors. A pure 180° reversal would not, which suggests a ferroelastic part, "
      "but line flattening and tip force could also contribute.")
    picture(FIG1, "**Fig. 1.** Bias at which each pixel of HH switched. The grains discussed in the text are the central grain, "
            "the grain to its right (*x* > 6 µm, *y* < 5 µm) and the grain below it.",
            "Maps of switching bias: measured, model with uniform field, model with a field per grain")

    p("Model", "Heading 1")
    p("We wrote a 2D time-dependent Ginzburg–Landau (TDGL) solver in C, in reduced units: ∂*p*/∂*t* = *a*(**x**)(*p* − *p*³) + *κ*∇²*p* + *m*_{g}*βV*(*t*). "
      "The inputs are the first measured image, the measured bias sequence and the grain boundaries traced from topography, which walls cannot cross. "
      "The random well depth *a*(**x**) pins walls. The factor *m*_{g} is the share of the field that drives switching in grain *g*, similar to a "
      "Schmid factor. We fitted five parameters (*β*, the strength and correlation length of *a*, and *m* for two grains) to the area curves of the grains, never to the pixel maps.")
    rows = [("HH", "Measured", "Uniform field", "Field per grain"),
            ("Error of area curves (weighted rms)", "–", "0.074", "0.042"),
            ("Final favored area, central / right / bottom", "0.92 / 0.69 / 1.00", "0.91 / 0.93 / 1.00", "0.99 / 0.67 / 0.99"),
            ("Rank correlation, switching frame (not fitted)", "–", "+0.40", "+0.52"),
            ("Share switched without a new bias maximum", "0.37", "0.51", "0.16")]
    widths = [2.85, 1.3, 1.25, 1.3]
    t = d.add_table(len(rows), 4, style="Table Grid")
    t.autofit = False
    for i, row in enumerate(rows):
        trp = t.rows[i]._tr.get_or_add_trPr()
        trp.append(OxmlElement("w:cantSplit"))
        for j, v in enumerate(row):
            cell = t.cell(i, j)
            cell.width = t.columns[j].width = Inches(widths[j])
            q = cell.paragraphs[0]
            q.paragraph_format.space_after = Pt(1)
            q.paragraph_format.space_before = Pt(1)
            q.paragraph_format.keep_with_next = True
            r = q.add_run(v)
            r.font.size, r.bold = Pt(9.5), i == 0
            if j:
                q.alignment = WD_ALIGN_PARAGRAPH.CENTER
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    q = p("The fitted factors are 1 (central, by definition), 0.70 (bottom) and 0.36 (right). With them the unswitched area appears in the "
          "right grain, as measured. Distance to the initial domains alone gives +0.39.")
    q.paragraph_format.space_before = Pt(6)
    picture(FIG2, "**Fig. 2.** Mean wall displacement per frame in HH. Left: measurement and model with a field per grain. "
            "Right: measured values against bias, by visit to that bias.",
            "Wall displacement per frame against frame number and against bias", width=6.0)

    p("Checks and limits", "Heading 1")
    p("**The model lacks slow motion.** When the bias drops, its walls nearly stop (3.1 nm per frame on average, below 1 nm in "
      "three frames), while the measured walls continue. Thermally activated motion is the likely missing part, but repeated "
      "scanning by the tip could have the same effect. The uniform-field fit "
      "errs the other way (0.51 in the table).")
    p("**The grain factor is fitted, not measured.** It may reflect crystal orientation or a different wall mobility. Its values depend on the "
      "frames used, but their order does not: a fit to frames 1 to 19 gives 0.57 (bottom) and 0.23 (right).")
    p("**Transfer to CC is partial.** With the HH parameters and *m* = 1 the model gives a favored area of 0.43 at 5 V (0.53 measured), "
      "and it ranks pixels worse than distance does (+0.28, +0.47).")
    p("**Two ideas did not hold up.** Machine learning on the first frame gave no robust gain on well-separated test areas "
      "(0.50, against 0.55 for the model). No creep exponent could be determined, because it depends on how the history is described.")
    p("Next steps: an orientation map (EBSD) to test the grain factors, and scans at constant bias with different "
      "waiting times to separate time from scanning.")
    p("Data: R. Proksch, Zenodo, doi 10.5281/zenodo.23320090 (CC BY 4.0). Code: MIT License.", "Caption")
    d.core_properties.title = "Ferroelectric switching in PZT ceramics"
    d.core_properties.author = ""
    d.core_properties.comments = ""
    d.save(OUT)


if __name__ == "__main__":
    figure_maps()
    document()
