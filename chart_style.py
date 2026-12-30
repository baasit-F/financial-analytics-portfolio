"""One plain chart style, shared by all five projects. Each chart is saved twice: for light and dark screens."""
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import to_hex

BLUE, GREY = "#225f87", "#a9c1d1"                      # blue marks the bar the story is about
DARK, SOFT, LINE, PAPER = "#14181b", "#4d565c", "#cfd5d8", "#ffffff"
FOR_DARK_SCREENS = {BLUE: "#6fb1da", GREY: "#56788c", DARK: "#f0f2f1", SOFT: "#b2bbc0", LINE: "#3a4348", PAPER: DARK}


def font(name):
    """The project's own fonts, or matplotlib's usual one if the files are missing."""
    path = Path(__file__).resolve().parent / "design" / "fonts" / f"{name}.ttf"
    if not path.exists():
        return "DejaVu Sans"
    font_manager.fontManager.addfont(path)
    return font_manager.FontProperties(fname=path).get_name()


HEADLINE = font("headline")
plt.rcParams.update({
    "font.family": font("label"), "font.size": 12, "text.parse_math": False,
    "text.color": DARK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT,
    "figure.facecolor": PAPER, "axes.facecolor": PAPER, "axes.edgecolor": LINE, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": LINE, "axes.axisbelow": True,
})


def new_chart(title, subtitle, left=0.09):
    fig, ax = plt.subplots(figsize=(8, 4.6))
    fig.subplots_adjust(top=0.76, left=left, right=0.96, bottom=0.13)
    fig.add_artist(plt.Line2D([0.03, 0.97], [0.985, 0.985], color=DARK, lw=3))
    fig.text(0.03, 0.955, title, fontsize=19, fontfamily=HEADLINE, va="top")
    fig.text(0.03, 0.880, textwrap.fill(subtitle, 88), fontsize=11, color=SOFT, va="top", linespacing=1.25)
    return fig, ax


def side_bars(ax, names, values, labels, highlight):
    """Horizontal bars with the number at the end. `highlight` lists the bars to color blue."""
    ax.barh(range(len(values)), values, height=0.6, color=[BLUE if i in highlight else GREY for i in range(len(values))])
    for i, (value, label) in enumerate(zip(values, labels)):
        ax.annotate(label, (max(value, 0), i), xytext=(6, 0), textcoords="offset points", va="center")
    ax.set_yticks(range(len(values)), names)
    ax.tick_params(axis="y", labelcolor=DARK)
    ax.invert_yaxis()
    ax.grid(False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_xlim(0, max(values) * 1.25)


def swap_colors(fig):
    """Change every color to its partner for dark screens. Finds all the changes first, so none is swapped twice."""
    changes = []
    for part in fig.findobj():
        kinds = ("facecolor", "edgecolor") if hasattr(part, "set_facecolor") else ("color", "markerfacecolor", "markeredgecolor")
        for kind in kinds:
            if not hasattr(part, f"get_{kind}"):
                continue
            color = getattr(part, f"get_{kind}")()
            if np.shape(color) == (1, 4):                  # a set of lines gives its color as a list of one
                color = color[0]
            new = FOR_DARK_SCREENS.get(to_hex(color)) if np.ndim(color) < 2 and len(color) else None
            if new:
                changes.append((getattr(part, f"set_{kind}"), new))
    for change, new in changes:
        change(new)


def save(fig, path):
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=160, metadata={"Software": None})
    swap_colors(fig)
    fig.savefig(path.with_name(f"{path.stem}_dark.png"), dpi=160, metadata={"Software": None})
    plt.close(fig)
