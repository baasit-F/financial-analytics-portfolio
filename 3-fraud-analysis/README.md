<img src="../design/pictures/3-fraud-analysis.png" width="100%" alt="2 in 3 confirmed frauds had a price under a tenth of normal, or over ten times it. Dots show fine reports close to the normal price and frauds far from it.">

# Fraud analysis: what do confirmed fraud reports have in common?

[Newsletter](newsletter.pdf) · [SQL](sql/fraud_analysis_4_main_query.sql) · [Python](python/fraud_analysis.py) · [Data](data/sales_reports.csv)

**Short answer:** a strange price. 851 of the 1,270 confirmed frauds had a unit price under a tenth of normal for that product, or over ten times normal. An odd price is a strong sign of fraud. It isn't proof of what caused it.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_1_fraud_by_price_dark.png"><img src="outputs/chart_1_fraud_by_price.png" width="100%" alt="Fraud by price"></picture>

## What else the data shows

- **It isn't a few bad sellers.** 692 salespeople had at least one confirmed fraud, and the top 20 account for 18% of it.
- **A simple rule works fairly well.** Flagging prices ten times too high or too low catches 67% of known fraud, and 69% of its flags are right.
- **There is a clear next step.** 2,375 reports with prices that extreme have never been inspected. They are listed in [reports_to_inspect_next.csv](outputs/reports_to_inspect_next.csv), biggest gap in money first.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_2_rule_test_dark.png"><img src="outputs/chart_2_rule_test.png" width="100%" alt="Rule test"></picture>

## What we can and can't say

- **Inspected reports may not be typical.** Inspectors chose what to check, so the fraud rate elsewhere could be lower.
- **There are no dates.** This data can't show whether fraud is rising or falling.
- **An odd price can be a typing mistake.** 379 inspected reports with extreme prices were fine.

<a href="newsletter.pdf"><img src="../design/pictures/3-fraud-analysis-newsletter.png" width="100%" alt="Read the full story as a newsletter"></a>

## How the SQL works

1. `create_table` and `check_the_data` load the reports and count the blanks.
2. `small_tables` works out unit prices, finds each product's middle price, and sets up the five price groups.
3. `main_query` keeps one row per report, joins the normal price by product, then joins the price group by range, and counts fraud in each group.
4. `drill_down` checks how much fraud comes from the top 20 salespeople.

This data has no dates, so rows are ordered by report number. No report number repeats, so keeping the first row is a safeguard and removes nothing.

<details>
<summary><b>See the main query</b></summary>

```sql
SELECT g.price_group,
       COUNT(*) AS inspected_reports,
       SUM(CASE WHEN r.inspection = 'fraud' THEN 1 ELSE 0 END) AS fraud_reports,
       ROUND(100.0 * SUM(CASE WHEN r.inspection = 'fraud' THEN 1 ELSE 0 END) / COUNT(*), 1) AS fraud_pct
FROM (
    SELECT report_id, product, inspection, unit_price,
           ROW_NUMBER() OVER (PARTITION BY report_id ORDER BY report_id) AS row_num
    FROM unit_prices
    WHERE inspection IN ('ok', 'fraud')
) r
LEFT JOIN normal_prices n
  ON n.product = r.product
LEFT JOIN price_groups g
  ON r.unit_price / n.normal_unit_price > g.over_times
 AND r.unit_price / n.normal_unit_price <= g.up_to_times
WHERE r.row_num = 1
GROUP BY g.price_group
ORDER BY g.price_group;
```

</details>

## How the Python works

It repeats the price groups in pandas and stops if the SQL disagrees. Then it tries six versions of the price rule and shows what each one catches and how often it is right.

Data: 401,146 sales reports from an unnamed company. See [data/SOURCE.md](data/SOURCE.md).

---

[Previous: Customer validation](../2-customer-validation) · [All five](../README.md) · [Next: Risk projections](../4-risk-projections)
