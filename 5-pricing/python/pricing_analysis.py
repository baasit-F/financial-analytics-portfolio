"""Why did shoppers get smaller discounts by the end of the year?"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent))
import chart_style as chart
from run_sql import main_result

# 1. Load the purchases and add each product's department.
purchases = pd.read_csv(HERE / "data" / "transactions.csv.gz", usecols=["week", "product_id", "sales_value", "retail_disc", "coupon_match_disc"])
products = pd.read_csv(HERE / "data" / "products.csv", usecols=["product_id", "department", "product_category"])
purchases = purchases.merge(products, on="product_id", how="left")
purchases["department"] = purchases["department"].fillna("UNKNOWN")

# 2. Shelf value is the price before discounts.
purchases["discount"] = purchases["retail_disc"] + purchases["coupon_match_disc"]
purchases["shelf_value"] = purchases["sales_value"] + purchases["discount"]

# 3. The discount rate each week, and in the first 13 weeks against weeks 40 to 52.
weekly = purchases.groupby("week")[["discount", "shelf_value"]].sum()
weekly_rate = 100 * weekly["discount"] / weekly["shelf_value"]
purchases["period"] = np.select([purchases["week"] <= 13, purchases["week"].between(40, 52)], ["start", "end"], "middle")
total = purchases.groupby("period")[["discount", "shelf_value"]].sum()
rate = 100 * total["discount"] / total["shelf_value"]
drop = rate["end"] - rate["start"]
print(f"Discount rate: {rate['start']:.2f}% at the start, {rate['end']:.2f}% at the end, change {drop:.2f} points")

# 4. How many points did each department move the store's rate?
dept = purchases.pivot_table(index="department", columns="period", values="discount", aggfunc="sum", fill_value=0)
moved = 100 * (dept["end"] / total.loc["end", "shelf_value"] - dept["start"] / total.loc["start", "shelf_value"])
assert np.isclose(moved.sum(), drop)                      # the parts must add up to the whole
sql = main_result("5-pricing").set_index("department")    # and match the SQL
assert np.allclose(moved[sql.index], sql["points_moved"], atol=0.006)
print(moved.sort_values().round(3).head(5).to_string())

# 5. Is the drop bigger than ordinary week-to-week noise? Shuffle the 26 weeks between
#    "start" and "end" 10,000 times and count how often luck gives a drop this big.
weeks = pd.concat([weekly.loc[1:13], weekly.loc[40:52]]).to_numpy()
rng = np.random.default_rng(0)
as_big = 0
for _ in range(10_000):
    mixed = rng.permutation(weeks)
    first, last = mixed[:13].sum(axis=0), mixed[13:].sum(axis=0)
    as_big += 100 * (last[0] / last[1] - first[0] / first[1]) <= drop
print(f"Shuffles with a drop at least this big: {as_big:,} of 10,000")

# 6. Inside produce, which items lost their discounts?
produce = purchases[(purchases["department"] == "PRODUCE") & (purchases["period"] != "middle")]
items = produce.pivot_table(index="product_category", columns="period", values=["discount", "shelf_value"], aggfunc="sum", fill_value=0)
change = (items["discount"]["end"] - items["discount"]["start"]).sort_values()
print(f"Produce discount dollars changed by {change.sum():,.0f}. Biggest falls:\n{change.head(4).round(0).to_string()}")
for item in ["GRAPES", "BERRIES"]:
    r = 100 * items["discount"].loc[item] / items["shelf_value"].loc[item]
    print(f"{item}: {r['start']:.1f}% off at the start, {r['end']:.1f}% at the end")

# 7. Charts.
fig, ax = chart.new_chart("Discounts eased only a little, and weeks vary a lot", "Discounts as a share of shelf prices, by week")
ax.plot(weekly_rate.loc[1:52], color=chart.GREY, lw=2)
for weeks_shown, period, color in [((1, 13), "start", chart.BLUE), ((40, 52), "end", chart.BLUE)]:
    ax.plot(weekly_rate.loc[weeks_shown[0]:weeks_shown[1]], color=color, lw=2)
    ax.hlines(rate[period], *weeks_shown, color=chart.DARK, lw=1.5)
    ax.annotate(f"Average {rate[period]:.1f}%", (sum(weeks_shown) / 2, 12.6), ha="center")
ax.set_ylim(12, 19)
ax.set_xlabel("Week (the scale starts at 12%)")
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
chart.save(fig, HERE / "outputs" / "chart_1_discount_rate.png")

top = moved.sort_values().head(5)
share = 100 * purchases[purchases["period"] == "end"].groupby("department")["shelf_value"].sum() / total.loc["end", "shelf_value"]
fig, ax = chart.new_chart("Produce is a small part of sales but a big part of the drop", "Points each department took off the store's discount rate", left=0.34)
chart.side_bars(ax, [f"{d.title().replace('Pckgd', 'packaged')} ({share[d]:.0f}% of sales)" for d in top.index], -top.to_numpy(), [f"{-v:.2f} points" for v in top], highlight=[1])
chart.save(fig, HERE / "outputs" / "chart_2_departments.png")
