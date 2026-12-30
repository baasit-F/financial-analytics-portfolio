"""One plain chart style, shared by all five projects."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, GREY = "#257de0", "#f47230", "#b8b8b8"   # blue marks the bar the story is about
DARK, SOFT = "#191919", "#666666"

plt.rcParams.update({
    "font.size": 10, "text.parse_math": False, "text.color": DARK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT,
    "axes.edgecolor": "#e6e6e6", "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e6e6e6", "axes.axisbelow": True,
})


def new_chart(title, subtitle, left=0.09):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    fig.subplots_adjust(top=0.80, left=left, right=0.94, bottom=0.13)
    fig.text(0.03, 0.94, title, fontsize=13, fontweight="bold", va="center")
    fig.text(0.03, 0.88, subtitle, fontsize=9.5, color=SOFT, va="center")
    return fig, ax


def side_bars(ax, names, values, labels, highlight):
    """Horizontal bars with the number at the end. `highlight` lists the bars to color blue."""
    ax.barh(range(len(values)), values, height=0.5, color=[BLUE if i in highlight else GREY for i in range(len(values))])
    for i, (value, label) in enumerate(zip(values, labels)):
        ax.annotate(label, (max(value, 0), i), xytext=(6, 0), textcoords="offset points", va="center")
    ax.set_yticks(range(len(values)), names)
    ax.tick_params(axis="y", labelcolor=DARK)
    ax.invert_yaxis()
    ax.grid(False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_xlim(0, max(values) * 1.25)


def save(fig, path):
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=150, metadata={"Software": None})
    plt.close(fig)
