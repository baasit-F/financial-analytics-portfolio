"""Draw the pictures used on the front page and at the top of each project.

Every dot, circle and bar comes from the project's own data file.

    python design/make_pictures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.collections import EllipseCollection
from matplotlib.patches import Circle, Polygon, Rectangle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "design" / "pictures"
OUT.mkdir(exist_ok=True)
YELLOW, INK, WHITE, BLUE, PALE = "#ffd84a", "#14181b", "#ffffff", "#225f87", "#a9c1d1"
HEAD, LABEL, TEXT = (font_manager.FontProperties(fname=ROOT / "design" / "fonts" / f"{n}.ttf") for n in ("headline", "label", "text"))
rng = np.random.default_rng(7)


def canvas(height, ground):
    """A blank picture 1,280 wide, with (0, 0) at the top left."""
    fig = plt.figure(figsize=(12.8, height / 100))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1280), ylim=(height, 0))
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 1280, height, color=ground, lw=0))
    return fig, ax


def write(ax, x, y, words, size, font=LABEL, color=INK, line=1.12, **more):
    """`size` is the height of the letters in picture units. `y` is the top of the first line."""
    for i, row in enumerate(words.split("\n")):
        ax.text(x, y + size * (0.80 + i * line), row, fontsize=size * 0.72, fontproperties=font, color=color, va="baseline", **more)


def dots(ax, xs, ys, size, colors):
    ax.add_collection(EllipseCollection(size, size, 0, units="xy", offsets=np.column_stack([xs, ys]), transOffset=ax.transData, facecolors=colors, linewidths=0))


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=150, metadata={"Software": None})
    plt.close(fig)


def card(ground, topic, number, sentence, ink, accent, size=212):
    fig, ax = canvas(520, ground)
    write(ax, 48, 40, topic, 42, color=ink)
    write(ax, 44, 98 + (212 - size) * 0.8, number, size, HEAD, accent)
    write(ax, 48, 326, sentence, 50, color=ink)
    return fig, ax


# ---------------------------------------------------------------- the data
loans = pd.read_csv(ROOT / "1-income-verification/data/loans.csv", usecols=["verified_income", "loan_status"])
late = loans["loan_status"].isin(["Late (16-30 days)", "Late (31-120 days)", "Charged Off"]).groupby(loans["verified_income"]).mean() * 1000
applicants = pd.read_csv(ROOT / "2-customer-validation/data/applications.csv")
unproven = applicants[(applicants["meets_credit_guidelines"] == 1) & (applicants["info_unverified"] == 1)]
reports = pd.read_csv(ROOT / "3-fraud-analysis/data/sales_reports.csv")
reports = reports[(reports["quantity"] > 0) & (reports["total_value"] > 0)].copy()
reports["unit"] = reports["total_value"] / reports["quantity"]
reports["times"] = reports["unit"] / reports.groupby("product")["unit"].transform("median")
banks = pd.read_csv(ROOT / "4-risk-projections/data/bank_failures.csv")
banks = banks[(banks["resolution"] == "failure") & banks["estimated_loss_usd"].notna()]


# ---------------------------------------------------------------- the pictures
def bars_banner(name, height, words, size, top_line):
    """The masthead: a row of ordinary bars, and one that is off the chart."""
    fig, ax = canvas(height, YELLOW)
    write(ax, 48, 34, top_line, 38)
    ax.add_patch(Rectangle((48, 92), 1184, 5, color=INK, lw=0))
    heights = np.array([.20, .26, .18, .30, .24, 1.6, .28])
    for i, h in enumerate(heights):
        x = 838 + i * 58
        ax.add_patch(Rectangle((x, height - h * (height - 97)), 46, h * (height - 97), color=BLUE if i == 5 else INK, lw=0))
    write(ax, 44, 126, words, size, HEAD, line=0.90)
    save(fig, name)


def income():
    fig, ax = card(BLUE, "1. Income verification", f"{late['Verified']:.0f} vs {late['Not Verified']:.0f}", "loans late in every 1,000.\nThe 17 had their income\nchecked. The 6 didn’t.", WHITE, YELLOW)
    for k, (group, title) in enumerate([("Verified", "Income checked"), ("Not Verified", "Not checked")]):
        x0, count = 742 + k * 262, round(late[group])
        xs, ys = np.meshgrid(np.arange(20) * 11.6, np.arange(50) * 7.6)
        color = np.array([PALE + "66"] * 1000, dtype=object)
        dots(ax, x0 + xs.ravel(), 98 + ys.ravel(), 5, color)
        chosen = rng.choice(1000, count, replace=False)
        dots(ax, x0 + xs.ravel()[chosen], 98 + ys.ravel()[chosen], 19, YELLOW)
        write(ax, x0 - 4, 42, title, 33, color=WHITE)
    save(fig, "1-income-verification")


def customer():
    n, no = len(unproven), int(unproven["rejected"].sum())
    fig, ax = card(INK, "2. Customer validation", f"{no} of {n}", "people with good credit were\nturned down when something\ncouldn’t be verified.", WHITE, YELLOW)
    for i in range(n):
        x, y = 806 + (i % 7) * 62, 50 + (i // 7) * 61
        color = YELLOW if i < no else "#4d5a63"
        ax.add_patch(Circle((x, y), 10.5, color=color, lw=0))
        ax.add_patch(matplotlib.patches.FancyBboxPatch((x - 13, y + 17), 26, 19, boxstyle="round,pad=0,rounding_size=9", color=color, lw=0))
        ax.add_patch(Rectangle((x - 13, y + 27), 26, 9, color=color, lw=0))
    write(ax, 793, 466, "Mortgage study published in 1996", 28, color=WHITE)
    save(fig, "2-customer-validation")


def fraud():
    known = reports[reports["inspection"] == "fraud"]
    share = ((known["times"] < 0.1) | (known["times"] > 10)).sum() / 1270
    assert 0.66 < share < 0.68
    fig, ax = card(YELLOW, "3. Fraud analysis", "2 in 3", "confirmed frauds had a price\nunder a tenth of normal,\nor over ten times it.", INK, INK)
    left, right = 716, 1240
    place = lambda t: left + (np.clip(np.log10(t), -3, 3) + 3) / 6 * (right - left)
    for kind, y0, color, title in [("ok", 150, INK, "Reports that were fine"), ("fraud", 352, BLUE, "Confirmed frauds")]:
        rows = reports[reports["inspection"] == kind].sample(1199, random_state=1)
        dots(ax, place(rows["times"]), y0 + rng.uniform(-52, 52, len(rows)), 6.5, color)
        write(ax, left, y0 - 104, title, 33)
    ax.plot([place(1)] * 2, [92, 418], color=INK, lw=2.4)
    for t, words, side in [(0.001, "far too cheap", "left"), (1, "normal", "center"), (1000, "far too much", "right")]:
        write(ax, place(t), 430, words, 31, ha=side)
    save(fig, "3-fraud-analysis")


def risk():
    fig, ax = card(BLUE, "4. Risk projections", "4 > 140", "Four bank failures in 2023\ncost more than all 140 in\n2009. Two were giants.", WHITE, YELLOW)
    scale = 124 / np.sqrt(banks["total_assets_usd"].max())        # circle area = bank size
    big = banks[banks["year"] == 2023].sort_values("total_assets_usd", ascending=False)["total_assets_usd"]
    small = banks[banks["year"] == 2009].sort_values("total_assets_usd", ascending=False)["total_assets_usd"]
    write(ax, 700, 40, "2009: 140 banks", 33, color=WHITE)
    placed = []
    for r in np.maximum(np.sqrt(small) * scale, 2.2):             # pack the small ones without overlap
        for step in range(4000):
            a, d = step * 2.4, 2.35 * np.sqrt(step)
            x, y = 812 + d * np.cos(a), 270 + d * np.sin(a)
            if all((x - px) ** 2 + (y - py) ** 2 > (r + pr + 2.4) ** 2 for px, py, pr in placed):
                placed.append((x, y, r))
                break
    for x, y, r in placed:
        ax.add_patch(Circle((x, y), r, color=PALE, lw=0))
    write(ax, 1018, 40, "2023: 4 banks", 33, color=WHITE)
    for (x, y), size in zip([(1122, 191), (1122, 405), (1000, 298), (1014, 298)], big):
        ax.add_patch(Circle((x, y), max(np.sqrt(size) * scale, 2.2), color=YELLOW, lw=0))
    save(fig, "4-risk-projections")


def grapes(ax, x0, y0, full, color, empty):
    """25 grapes. The filled share is the discount: 25 grapes = 25% off."""
    rows, k = [6, 6, 5, 4, 3, 1], 0
    ax.add_patch(Polygon([(x0 - 5, y0 - 26), (x0 + 5, y0 - 26), (x0 + 18, y0 - 84), (x0 + 6, y0 - 86)], color=PALE, lw=0))
    ax.add_patch(matplotlib.patches.Ellipse((x0 + 52, y0 - 60), 84, 38, angle=-18, color=PALE, lw=0))
    for r, n in enumerate(rows):
        for i in range(n):
            x, y = x0 + (i - (n - 1) / 2) * 41, y0 + r * 38
            part = min(max(full - k, 0), 1)
            ax.add_patch(Circle((x, y), 19.5, color=empty, lw=0))
            if part > 0:
                ax.add_patch(Circle((x, y), 19.5 * np.sqrt(part), color=color, lw=0))
                ax.add_patch(Circle((x - 6, y - 7), 4.2 * part, color=WHITE, lw=0, alpha=.75))
            k += 1


def pricing():
    fig, ax = card(INK, "5. Pricing", "3.5% off", "Grapes ended the year\nbarely discounted. They\nstarted it 24.8% off.", WHITE, YELLOW, 196)
    for x, full, title in [(866, 24.8, "Start of year"), (1130, 3.5, "End of year")]:
        grapes(ax, x, 196, full, YELLOW, "#333d44")
        write(ax, x, 42, title, 33, color=WHITE, ha="center")
        write(ax, x, 440, f"{full}% off", 38, HEAD, WHITE, ha="center")
    save(fig, "5-pricing")


bars_banner("banner", 560, "Five strange\nnumbers.\nWhat’s behind\nthem?", 112, "Root cause analysis with SQL and Python, on real public data")
income(), customer(), fraud(), risk(), pricing()
