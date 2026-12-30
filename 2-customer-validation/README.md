<img src="../design/pictures/2-customer-validation.png" width="100%" alt="23 of 49 people with good credit were turned down when something couldn't be verified. Mortgage study published in 1996.">

# Customer validation: were applicants rejected for missing proof, or for weaker credit?

[Newsletter](newsletter.pdf) · [SQL](sql/customer_validation_4_main_query.sql) · [Python](python/customer_validation_analysis.py) · [Data](data/applications.csv)

This is old data: the study behind it was published in 1996. It covers information that couldn't be verified on mortgage applications, not modern ID checks.

**Short answer:** weaker credit explains some of it, but missing proof goes with rejection even when credit is good. Among people who met the credit guidelines, 47% (23 of 49 people) were rejected when something couldn't be verified, against 5% of the rest.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_1_rejection_rates_dark.png"><img src="outputs/chart_1_rejection_rates.png" width="100%" alt="Rejection rates"></picture>

| | Applicants | Rejected | Actual rate | With the same credit history |
|---|---|---|---|---|
| Verified | 1,902 | 189 | 9.9% | 11.0% |
| Could not verify | 85 | 55 | 64.7% | 50.5% |

## What we can and can't say

- **It isn't likely to be luck.** In 10,000 random draws of 49 people with good credit, the most rejections seen was 10. The real number was 23.
- **The two groups look alike in other ways.** Among people with good credit, debt, loan size against price and past bankruptcy were similar.
- **It's still not proof of cause.** Something the data doesn't record could explain both the missing proof and the rejection.

**What a lender could try:** ask for the missing document before deciding, starting with applicants who already meet the credit guidelines.

<a href="newsletter.pdf"><img src="../design/pictures/2-customer-validation-newsletter.png" width="100%" alt="Read the full story as a newsletter"></a>

## How the SQL works

1. `create_table` and `check_the_data` load the applications and find two rows with no credit result, which are left out.
2. `small_tables` labels each application, then counts applicants by verification and credit history, and by credit history overall.
3. `main_query` keeps one row per application, joins the counts on both fields, and shows the actual rejection rate next to the rate with the same credit history.
4. `drill_down` shows all four groups.

This data has no dates, so rows are ordered by record number. There are no repeated record numbers, so keeping the first row is a safeguard and removes nothing.

<details>
<summary><b>See the main query</b></summary>

```sql
SELECT a.verification,
       COUNT(*) AS applicants,
       SUM(a.rejected) AS rejections,
       ROUND(100.0 * SUM(a.rejected) / COUNT(*), 1) AS actual_rejected_pct,
       ROUND(100.0 * SUM(1.0 * a.rejected * m.all_applicants / c.applicants)
                   / SUM(1.0 * m.all_applicants / c.applicants), 1) AS same_credit_rejected_pct
FROM (
    SELECT application_id, verification, credit_history, rejected,
           ROW_NUMBER() OVER (PARTITION BY application_id ORDER BY application_id) AS row_num
    FROM applications_marked
) a
LEFT JOIN applicants_by_credit c
  ON c.verification = a.verification
 AND c.credit_history = a.credit_history
LEFT JOIN credit_mix m
  ON m.credit_history = a.credit_history
WHERE a.row_num = 1
GROUP BY a.verification
ORDER BY actual_rejected_pct;
```

</details>

## How the Python works

It repeats the calculation in pandas and stops if the SQL disagrees. Then it draws 49 random people with good credit, 10,000 times, to see how many rejections luck alone would give.

Data: 1,989 mortgage applications in the Boston area. See [data/SOURCE.md](data/SOURCE.md).

---

[Previous: Income verification](../1-income-verification) · [All five](../README.md) · [Next: Fraud analysis](../3-fraud-analysis)
