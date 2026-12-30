<img src="../design/pictures/1-income-verification.png" width="100%" alt="17 vs 6 loans late in every 1,000. The 17 had their income checked, the 6 didn't. Two grids of 1,000 dots show the late loans.">

# Income verification: why did loans with verified income go late more often?

[Newsletter](newsletter.pdf) · [SQL](sql/income_verification_4_main_query.sql) · [Python](python/income_verification_analysis.py) · [Data](data/loans.csv)

**Short answer:** partly because riskier loans were checked more. Risk grade explains only part of the gap, and this data can't say what explains the rest.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_1_late_rates_dark.png"><img src="outputs/chart_1_late_rates.png" width="100%" alt="Late rates by income check"></picture>

| Income check | Loans | Late | Actual late rate | With the same mix of grades |
|---|---|---|---|---|
| Not Verified | 3,594 | 22 | 0.61% | 0.79% |
| Source Verified | 4,116 | 49 | 1.19% | 1.19% |
| Verified | 2,290 | 40 | 1.75% | 1.61% |

## What we can and can't say

- **Checking income doesn't cause late payment here.** The lender chose which loans to check, so checked loans were different from the start.
- **The gap left over is unlikely to be luck.** Something other than grade is involved, such as why a loan was picked for a check.
- **The numbers are small.** Only 111 of 10,000 loans were late, and the loans were still new when the data was captured.

<a href="newsletter.pdf"><img src="../design/pictures/1-income-verification-newsletter.png" width="100%" alt="Read the full story as a newsletter"></a>

## How the SQL works

1. `create_table` makes the loans table, and `check_the_data` counts rows, blanks and loan statuses.
2. `small_tables` marks each loan late or not, then counts loans by income check and grade, and by grade overall. The few E, F and G loans are grouped.
3. `main_query` keeps the first row for each loan by date, so a repeated loan can only count once. It then joins the counts, on both income check and grade, and shows the actual late rate next to the rate with the same mix of grades.

This file has no repeated loans, so keeping the first row is a safeguard and removes nothing.

<details>
<summary><b>See the main query</b></summary>

```sql
SELECT l.verified_income,
       COUNT(*) AS loans,
       SUM(l.is_late) AS late_loans,
       ROUND(100.0 * SUM(l.is_late) / COUNT(*), 2) AS actual_late_pct,
       ROUND(100.0 * SUM(1.0 * l.is_late * m.all_loans / g.loans)
                   / SUM(1.0 * m.all_loans / g.loans), 2) AS same_mix_late_pct
FROM (
    SELECT loan_id, issue_date, verified_income, risk_grade, is_late,
           ROW_NUMBER() OVER (PARTITION BY loan_id ORDER BY issue_date) AS row_num
    FROM loans_marked
) l
LEFT JOIN late_by_grade g
  ON g.verified_income = l.verified_income
 AND g.risk_grade = l.risk_grade
LEFT JOIN grade_mix m
  ON m.risk_grade = l.risk_grade
WHERE l.row_num = 1
GROUP BY l.verified_income
ORDER BY actual_late_pct;
```

</details>

## How the Python works

It repeats the calculation in pandas and stops if the SQL disagrees. Then it tests for luck: it shuffles the income check labels among loans of the same grade 5,000 times. Only 5 of those shuffles made a gap as big as the real one.

Data: 10,000 LendingClub loans from early 2018. See [data/SOURCE.md](data/SOURCE.md).

---

[All five](../README.md) · [Next: Customer validation](../2-customer-validation)
