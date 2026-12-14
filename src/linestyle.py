"""Line-chart style used for ALL line plots, in every project (user request 2026-12-11).
Reference: ~/research/projects/coursework/MATSCEN7193/paper/draft_v7_2026-12-09.docx, Fig. 2(a) and Fig. 5(b);
source of the settings: that paper's code/paperstyle.py (copied here unchanged in apply()).

Look: Times New Roman text + STIX math, closed box (four spines), inward major + minor ticks on all four sides,
thin lines (axes 0.6 pt, data 1.0 pt), no grid, frameless legend, panel label "(a)" plain (not bold) inside the
top-left corner of the box, white background.
Colours: dark blue C1 and dark red C3 for the two main series, black / grey for references (thin grey dotted line
for zero or a marked value).  Two kinds of the same series: solid + filled circle (e.g. measured / main) vs dashed +
open square (e.g. model / control).
More than two series (not in the reference paper; extension, keep the same restraint): SERIES below, in order.

No per-seed / per-replicate scatter on top of the lines: plot the mean line only (user, 2026-12-11).

Usage:
    import sys, os; sys.path.insert(0, os.path.expanduser("~/research/shared_utils"))
    import linestyle as ls
    ls.apply()                      # size=9 for a journal column; use ~12-14 for slides
    ax.plot(x, y, color=ls.C1, marker="o", label="...")
    ax.plot(x, y2, color=ls.C1, ls="--", marker="s", mfc="none", label="...")
    ax.axhline(0, **ls.REF)
    ls.label(ax, "(a)")
    ls.save(fig, "path/without_ext")          # PNG only by default
"""
import matplotlib

C1, C3 = '#1f3f73', '#a83232'      # dark blue, dark red (reference paper)
K, G = '#000000', '#7a7a7a'
SERIES = [C1, C3, K, G, '#2e6b3f', '#9c6b1f']   # beyond C1/C3: black, grey, dark green, ochre (extension)
REF = dict(color=G, lw=0.6, ls=':')             # zero line / marked value, as the dotted T_x line in Fig. 2(a)


def apply(size=9):
    matplotlib.rcParams.update({
        'font.family': 'serif', 'font.serif': ['Times New Roman', 'STIXGeneral'], 'mathtext.fontset': 'stix',
        'font.size': size, 'axes.labelsize': size, 'xtick.labelsize': size - 0.5, 'ytick.labelsize': size - 0.5,
        'legend.fontsize': size - 1, 'legend.frameon': False, 'legend.handlelength': 1.8,
        'axes.linewidth': 0.6, 'lines.linewidth': 1.0, 'lines.markersize': 3.5,
        'axes.spines.top': True, 'axes.spines.right': True, 'axes.edgecolor': K, 'axes.labelcolor': K,
        'axes.grid': False, 'axes.titleweight': 'normal', 'mathtext.default': 'it',
        'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
        'xtick.major.size': 3, 'ytick.major.size': 3, 'xtick.minor.size': 1.6, 'ytick.minor.size': 1.6,
        'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'xtick.minor.width': 0.5, 'ytick.minor.width': 0.5,
        'xtick.color': K, 'ytick.color': K, 'xtick.labelcolor': K, 'ytick.labelcolor': K,
        'xtick.minor.visible': True, 'ytick.minor.visible': True,
        'savefig.dpi': 600, 'figure.facecolor': 'white', 'savefig.facecolor': 'white', 'axes.facecolor': 'white',
    })
    # scale stroke widths/ticks with the font when used larger (slides)
    if size > 9:
        f = size / 9.0
        matplotlib.rcParams.update({k: matplotlib.rcParams[k] * f for k in (
            'axes.linewidth', 'lines.linewidth', 'lines.markersize', 'xtick.major.size', 'ytick.major.size',
            'xtick.minor.size', 'ytick.minor.size', 'xtick.major.width', 'ytick.major.width',
            'xtick.minor.width', 'ytick.minor.width')})


def label(ax, s, x=0.04, y=0.95):
    ax.text(x, y, s, transform=ax.transAxes, ha='left', va='top')


def save(fig, path_noext, dpi=300, tiff=False):
    """PNG (default). tiff=True adds the journal TIFF (1000 dpi, LZW) as in the reference paper."""
    fig.savefig(path_noext + '.png', dpi=dpi)
    if tiff:
        fig.savefig(path_noext + '.tiff', dpi=1000, pil_kwargs={'compression': 'tiff_lzw'})
