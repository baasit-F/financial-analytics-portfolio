"""Why did a few failures in 2023 cost more than 140 in 2009, and what could a coming year cost?"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent))
import chart_style as chart
from run_sql import main_result

BILLION = 1e9

# 1. Load the list. Keep real failures that have both a size and a loss estimate.
banks = pd.read_csv(HERE / "data" / "bank_failures.csv")
failures = banks[(banks["resolution"] == "failure") & banks["estimated_loss_usd"].notna() & banks["total_assets_usd"].notna()].copy()

# 2. Split each year's cost into three parts: how many, how big, and what share was lost.
years = failures.groupby("year").agg(failed=("name", "size"), assets=("total_assets_usd", "sum"), loss=("estimated_loss_usd", "sum"))
years["average_size"] = years["assets"] / years["failed"]
years["loss_rate"] = years["loss"] / years["assets"]
print(years.loc[[2009, 2023]].round(3))

# 3. Check: the SQL must give the same answer.
sql = main_result("4-risk-projections").set_index("year")
assert np.allclose(years.loc[sql.index, "loss"] / BILLION, sql["total_loss_billions"], atol=0.06)

# 4. Which part made 2023 expensive? Change one part at a time, starting from 2009.
a, b = years.loc[2009], years.loc[2023]
steps = {"2009": a.failed * a.average_size * a.loss_rate,
         "fewer failures": b.failed * a.average_size * a.loss_rate,
         "much bigger banks": b.failed * b.average_size * a.loss_rate,
         "smaller share lost (2023)": b.failed * b.average_size * b.loss_rate}
print({k: round(float(v) / BILLION, 1) for k, v in steps.items()})


# 5. Project a year's cost by replaying history. For each pretend year: borrow the number of failures
#    from a random real year, then pick that many real failed banks at random and add up their losses.
def pretend_years(first, last, tries=20_000):
    rng = np.random.default_rng(0)
    counts = [years["failed"].get(y, 0) for y in range(first, last + 1)]
    losses = failures.loc[failures["year"].between(first, last), "estimated_loss_usd"].to_numpy()
    return np.array([rng.choice(losses, n).sum() for n in rng.choice(counts, tries)]) / BILLION


future = pretend_years(2001, 2025)
print("From 2001-2025 history, $ billions:", {f"{p}th": round(float(np.percentile(future, p)), 2) for p in (50, 75, 90, 95)}, "average", round(future.mean(), 1))

# 6. Test the method honestly: would history up to 2007 have warned us about 2008 to 2010?
past = pretend_years(1993, 2007)
real = years["loss"].reindex(range(2008, 2011)) / BILLION
print("From 1993-2007 history: 95th", round(float(np.percentile(past, 95)), 2), "worst of 20,000", round(past.max(), 2), "| real:", real.round(1).to_dict())

# 7. Loss rate by bank size, since 2008.
recent = failures[failures["year"] >= 2008]
size = pd.cut(recent["total_assets_usd"], [0, 1e8, 1e9, 1e10, np.inf], right=False,
              labels=["Under $100 million", "$100 million to $1 billion", "$1 to $10 billion", "$10 billion and up"])
by_size = recent.groupby(size, observed=True)[["estimated_loss_usd", "total_assets_usd"]].sum()
by_size["banks"] = recent.groupby(size, observed=True).size()
by_size["rate"] = 100 * by_size["estimated_loss_usd"] / by_size["total_assets_usd"]

# 8. Charts.
shown = (years["loss"] / BILLION).reindex(range(2001, 2026)).fillna(0)
fig, ax = chart.new_chart("A few very large failures can outweigh a crisis year", "Estimated loss from bank failures each year, $ billions (Signature Bank, 2023, has no estimate and is left out)")
ax.bar(shown.index, shown, width=0.6, color=[chart.BLUE if y in (2009, 2023) else chart.GREY for y in shown.index])
for y in (2009, 2023):
    ax.annotate(f"${shown[y]:.1f} billion\n{years['failed'][y]} banks", (y, shown[y]), xytext=(0, 4), textcoords="offset points", ha="center", va="bottom")
ax.set_ylim(0, 42)
chart.save(fig, HERE / "outputs" / "chart_1_loss_by_year.png")

fig, ax = chart.new_chart("Bigger banks lose a smaller share, but of far more money", "Loss as a share of bank assets, failures since 2008, by size of bank", left=0.25)
labels = [f"{r['rate']:.1f}% lost, ${r['estimated_loss_usd'] / BILLION:.1f} billion from {int(r['banks'])} banks" for _, r in by_size.iterrows()]
chart.side_bars(ax, list(by_size.index), by_size["rate"].to_numpy(), labels, highlight=[3])
ax.set_xlim(0, 45)
chart.save(fig, HERE / "outputs" / "chart_2_loss_rate_by_size.png")
