"""Do loans with verified income really go late more often, or were they riskier to begin with?"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent))
import chart_style as chart
from run_sql import main_result

LATE = ["Late (16-30 days)", "Late (31-120 days)", "Charged Off"]

# 1. Load the loans and mark each one late or not.
loans = pd.read_csv(HERE / "data" / "loans.csv")
loans["is_late"] = loans["loan_status"].isin(LATE)
loans["risk_grade"] = loans["grade"].replace({"E": "E-G", "F": "E-G", "G": "E-G"})

# 2. The actual late rate for each kind of income check.
actual = loans.groupby("verified_income")["is_late"].mean()

# 3. The late rate if every group had the same mix of grades:
#    take the rate inside each grade, then average using one shared mix.
rate_in_grade = loans.pivot_table(index="risk_grade", columns="verified_income", values="is_late")
shared_mix = loans["risk_grade"].value_counts(normalize=True)
same_mix = rate_in_grade.mul(shared_mix, axis=0).sum()

# 4. Check: the SQL must give the same answer.
sql = main_result("1-income-verification").set_index("verified_income")
assert np.allclose(100 * actual, sql["actual_late_pct"], atol=0.006)
assert np.allclose(100 * same_mix, sql["same_mix_late_pct"], atol=0.006)

# 5. Could the gap that is left be luck? Shuffle the income check labels among loans of the
#    same grade, 5,000 times, and count how often luck alone makes a gap this big.
two_groups = loans[loans["verified_income"].isin(["Verified", "Not Verified"])]
grade_code = two_groups["risk_grade"].astype("category").cat.codes.to_numpy()
verified = (two_groups["verified_income"] == "Verified").to_numpy()
late = two_groups["is_late"].to_numpy()
weights = shared_mix.sort_index().to_numpy()


def gap(labels):
    rates = [np.bincount(grade_code[labels == side], late[labels == side], 5) / np.bincount(grade_code[labels == side], minlength=5)
             for side in (True, False)]
    return ((rates[0] - rates[1]) * weights).sum()


rng = np.random.default_rng(0)
in_grade_order = np.argsort(grade_code, kind="stable")
real_gap, as_big = gap(verified), 0
for _ in range(5000):
    # Sorting by grade plus a random number shuffles loans inside each grade only
    shuffled = np.empty_like(verified)
    shuffled[in_grade_order] = verified[np.lexsort((rng.random(len(verified)), grade_code))]
    as_big += gap(shuffled) >= real_gap
print(f"Actual late %:\n{(100 * actual).round(2).to_string()}\nSame-mix late %:\n{(100 * same_mix).round(2).to_string()}")
print(f"Shuffles with a gap at least this big: {as_big} of 5,000")

# 6. Chart: the actual rate next to the like-for-like rate.
order = ["Not Verified", "Source Verified", "Verified"]
fig, ax = chart.new_chart("Risk grade explains part of the gap, not all of it", "Share of loans 16 or more days late or charged off")
for shift, rates, color, name in [(-0.14, actual, chart.GREY, "Actual"), (0.14, same_mix, chart.BLUE, "If every group had the same mix of grades")]:
    bars = ax.bar(np.arange(3) + shift, 100 * rates[order], width=0.26, color=color, label=name)
    ax.bar_label(bars, fmt="%.2f%%", padding=3)
ax.set_xticks(range(3), order)
ax.set_yticks([])
ax.set_ylim(0, 2.2)
ax.legend(loc="upper left")
chart.save(fig, HERE / "outputs" / "chart_1_late_rates.png")
