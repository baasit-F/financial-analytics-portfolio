"""Were applicants rejected for missing proof, or for weaker credit?"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent))
import chart_style as chart
from run_sql import main_result

# 1. Load the applications. 666 means "not recorded", so drop those two rows.
applications = pd.read_csv(HERE / "data" / "applications.csv")
applications = applications[applications["meets_credit_guidelines"].isin([0, 1])]

# 2. Count applicants and rejections in each of the four groups.
groups = applications.groupby(["meets_credit_guidelines", "info_unverified"])["rejected"].agg(["size", "sum", "mean"])
print(groups.round(3))

# 3. Give both groups the same credit history, then compare again.
rate = groups["mean"].unstack()
shared_mix = applications["meets_credit_guidelines"].value_counts(normalize=True)
same_credit = rate.mul(shared_mix, axis=0).sum()

# 4. Check: the SQL must give the same answer.
sql = main_result("2-customer-validation").set_index("verification")["same_credit_rejected_pct"]
assert np.allclose(100 * same_credit[[0, 1]], sql[["Verified", "Could not verify"]], atol=0.06)

# 5. Could it be luck? Look only at people who met the credit guidelines. Shuffle who was
#    "unverified" 10,000 times and see how many rejections 49 random people would have had.
good_credit = applications[applications["meets_credit_guidelines"] == 1]
unverified = good_credit[good_credit["info_unverified"] == 1]
rng = np.random.default_rng(0)
by_luck = np.array([rng.choice(good_credit["rejected"], len(unverified), replace=False).sum() for _ in range(10_000)])
print(f"Real rejections: {unverified['rejected'].sum()} of {len(unverified)}. Most seen by luck in 10,000 tries: {by_luck.max()}")

# 6. Are the two good-credit groups alike in other ways? If not, something else could explain it.
print(good_credit.groupby("info_unverified")[["debt_pct_of_income", "loan_to_price", "self_employed", "filed_bankruptcy"]].mean().round(3).to_string())

# 7. Chart: rejection rate in each group, with the number of people beside it.
names, values, labels = [], [], []
for credit, credit_name in [(1, "Met credit guidelines"), (0, "Below credit guidelines")]:
    for missing, proof in [(0, "verified"), (1, "could not verify")]:
        row = groups.loc[(credit, missing)]
        names.append(f"{credit_name}, {proof}")
        values.append(100 * row["mean"])
        labels.append(f"{100 * row['mean']:.0f}%  ({int(row['sum'])} of {int(row['size']):,} people)")
fig, ax = chart.new_chart("Missing proof goes with rejection, even when credit is good", "Share of mortgage applications rejected, Boston area, study published in 1996", left=0.40)
chart.side_bars(ax, names, values, labels, highlight=[1])
ax.set_xlim(0, 136)
chart.save(fig, HERE / "outputs" / "chart_1_rejection_rates.png")
