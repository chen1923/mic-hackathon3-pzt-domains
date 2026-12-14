"""THE line-chart style for all projects, slides and papers (user 2026-12-14: "以后originlab+time new romans就是我们的
专业绘图风格。所有project都是这样").  OriginLab-like look with Times New Roman.  linestyle.py (MATSCEN7193 draft_v7) is
kept only so old scripts still run.

Look (as Origin's default 2D line + symbol graph): Times New Roman text + STIX math, thick black frame (1.5 pt) with top/right lines,
ticks pointing in on bottom/left only, minor ticks, no grid, frameless legend, large filled symbols, 1.5 pt lines.
Colours: Origin's classic colour-increment list, saturated and easy to tell apart:
  Black, Red, Blue, Green (dark, #008000), Magenta, Olive, Navy, Purple, Wine, Dark Cyan.
Each series gets its own colour AND its own symbol (square, circle, up triangle, down triangle, diamond, ...), so it can
be told apart in greyscale too.  A second kind of the same series (e.g. mirror / model): dashed line, open symbol.

Same API as linestyle.py so a script can switch with `import originstyle as ls`:
    ls.apply(12); color=ls.SERIES[k], marker=ls.MARKERS[k]; ax.axhline(0, **ls.REF); ls.label(ax, "(a)"); ls.save(fig, p)
"""
import matplotlib

K, R, B, G = "#000000", "#FF0000", "#0000FF", "#008000"
M, OLIVE, NAVY, PURPLE, WINE, DCYAN = "#FF00FF", "#808000", "#000080", "#800080", "#800000", "#008080"
GREY = "#808080"
SERIES = [K, R, B, G, M, OLIVE, NAVY, PURPLE, WINE, DCYAN]
MARKERS = ["s", "o", "^", "v", "D", "<", ">", "p", "h", "*"]
# linestyle.py names, so scripts written for it keep working
C1, C3 = B, R
REF = dict(color=GREY, lw=0.8, ls=":")


def apply(size=12):
    """size ~12-14 for slides, ~9 for a journal column."""
    matplotlib.rcParams.update({
        "font.family": "serif", "font.serif": ["Times New Roman", "STIXGeneral"], "mathtext.fontset": "stix",
        "mathtext.default": "it",
        "font.size": size, "axes.labelsize": size + 1, "xtick.labelsize": size, "ytick.labelsize": size,
        "legend.fontsize": size - 1, "legend.frameon": False, "legend.handlelength": 2.2,
        "axes.linewidth": 1.5, "lines.linewidth": 1.5, "lines.markersize": 7.5, "lines.markeredgewidth": 1.2,
        "axes.spines.top": True, "axes.spines.right": True, "axes.edgecolor": K, "axes.labelcolor": K,
        "axes.grid": False, "axes.titleweight": "normal",
        "xtick.direction": "in", "ytick.direction": "in", "xtick.top": False, "ytick.right": False,
        "xtick.major.size": 6, "ytick.major.size": 6, "xtick.minor.size": 3, "ytick.minor.size": 3,
        "xtick.major.width": 1.5, "ytick.major.width": 1.5, "xtick.minor.width": 1.0, "ytick.minor.width": 1.0,
        "xtick.color": K, "ytick.color": K, "xtick.labelcolor": K, "ytick.labelcolor": K,
        "xtick.minor.visible": True, "ytick.minor.visible": True,
        "figure.facecolor": "white", "savefig.facecolor": "white", "axes.facecolor": "white",
    })


def label(ax, s, x=0.04, y=0.95):
    ax.text(x, y, s, transform=ax.transAxes, ha="left", va="top")


def save(fig, path_noext, dpi=200):
    fig.savefig(path_noext + ".png", dpi=dpi)
