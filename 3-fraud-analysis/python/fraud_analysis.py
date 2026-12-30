"""What do confirmed fraud reports have in common, and where should inspectors look next?"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent))
import chart_style as chart
from run_sql import main_result

# 1. Load the reports and work out the price per unit.
reports = pd.read_csv(HERE / "data" / "sales_reports.csv")
priced = reports[(reports["quantity"] > 0) & (reports["total_value"] > 0)].copy()
priced["unit_price"] = priced["total_value"] / priced["quantity"]

# 2. A product's normal price is its middle (median) price. How many times normal is each report?
priced["normal_price"] = priced.groupby("product")["unit_price"].transform("median")
priced["times_normal"] = priced["unit_price"] / priced["normal_price"]

# 3. Fraud rate in each price group, using only the reports that were inspected.
names = ["Under a tenth of normal", "A tenth to half", "Close to normal", "2 to 10 times normal", "Over 10 times normal"]
priced["price_group"] = pd.cut(priced["times_normal"], [0, 0.1, 0.5, 2, 10, np.inf], labels=names)
inspected = priced[priced["inspection"] != "unkn"].copy()
inspected["is_fraud"] = inspected["inspection"] == "fraud"
groups = inspected.groupby("price_group", observed=True)["is_fraud"].agg(["size", "sum", "mean"])
print(groups.round(3))

# 4. Check: the SQL must give the same answer.
sql = main_result("3-fraud-analysis")
assert (groups["size"].to_numpy() == sql["inspected_reports"].to_numpy()).all()
assert (groups["sum"].to_numpy() == sql["fraud_reports"].to_numpy()).all()

# 5. Try simple rules: flag a report when the price is N times too high or too low.
#    "Caught" is the share of all known fraud. "Right" is how often a flag was really fraud.
all_fraud = (reports["inspection"] == "fraud").sum()
rules = []
for n in [2, 3, 5, 10, 20, 50]:
    flagged = inspected[(inspected["times_normal"] > n) | (inspected["times_normal"] < 1 / n)]
    rules.append({"times_off": n, "flagged": len(flagged), "fraud": flagged["is_fraud"].sum(),
                  "caught_pct": 100 * flagged["is_fraud"].sum() / all_fraud, "right_pct": 100 * flagged["is_fraud"].mean()})
rules = pd.DataFrame(rules)
print(rules.round(1).to_string(index=False))

# 6. Use the 10-times rule on reports nobody has inspected, biggest gap in money first.
to_do = priced[(priced["inspection"] == "unkn") & ((priced["times_normal"] > 10) | (priced["times_normal"] < 0.1))].copy()
to_do["money_gap"] = (to_do["total_value"] - to_do["normal_price"] * to_do["quantity"]).abs()
columns = ["report_id", "salesperson", "product", "quantity", "total_value", "unit_price", "normal_price", "times_normal", "money_gap"]
(HERE / "outputs").mkdir(exist_ok=True)
to_do.sort_values("money_gap", ascending=False)[columns].round(4).to_csv(HERE / "outputs" / "reports_to_inspect_next.csv", index=False)
print(f"Uninspected reports with an extreme price: {len(to_do):,} of {(reports['inspection'] == 'unkn').sum():,}")

# 7. Charts.
fig, ax = chart.new_chart("Extreme prices are a strong sign of fraud", "Share of inspected reports that were fraud, by how the unit price compares with normal for the product", left=0.26)
labels = [f"{100 * r['mean']:.1f}%  ({int(r['sum'])} of {int(r['size']):,})" for _, r in groups.iterrows()]
chart.side_bars(ax, names, 100 * groups["mean"].to_numpy(), labels, highlight=[0, 4])
ax.set_xlim(0, 112)
chart.save(fig, HERE / "outputs" / "chart_1_fraud_by_price.png")

fig, ax = chart.new_chart("A stricter price rule is right more often, but catches less", "Inspected reports flagged when the price is this many times too high or too low")
for column, color, name, gap in [("caught_pct", chart.BLUE, "Share of known fraud caught", -17), ("right_pct", chart.DARK, "Share of flags that were fraud", 9)]:
    ax.plot(range(len(rules)), rules[column], "o-", color=color, lw=2, ms=7, label=name)
    for i in (0, 3, 5):
        ax.annotate(f"{rules[column][i]:.0f}%", (i, rules[column][i]), xytext=(0, gap), textcoords="offset points", ha="center")
ax.set_xticks(range(len(rules)), [f"{n} times" for n in rules["times_off"]])
ax.set_ylim(0, 108)
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
ax.legend(loc="lower center", ncols=2)
chart.save(fig, HERE / "outputs" / "chart_2_rule_test.png")
