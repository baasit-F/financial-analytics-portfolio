<img src="../design/pictures/5-pricing.png" width="100%" alt="3.5% off: grapes ended the year barely discounted. They started it 24.8% off. Two bunches of grapes show the change.">

# Pricing: why did shoppers get smaller discounts by the end of the year?

[Newsletter](newsletter.pdf) · [SQL](sql/pricing_4_main_query.sql) · [Python](python/pricing_analysis.py) · [Data](data/transactions.csv.gz)

**Short answer:** discounts slipped from 14.8% to 14.2% of shelf prices. Produce is 6% of sales but over a third of that drop. The biggest falls inside produce were in grapes and berries.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_2_departments_dark.png"><img src="outputs/chart_2_departments.png" width="100%" alt="Points by department"></picture>

## Finding the cause

- **Grapes:** 24.8% off in the first 13 weeks, 3.5% off in weeks 40 to 52.
- **Berries:** 18.0% off at the start, 4.0% off at the end.
- **Grocery:** it moved the rate most, but it is half of all sales and its own discount barely changed.

<picture><source media="(prefers-color-scheme: dark)" srcset="outputs/chart_1_discount_rate_dark.png"><img src="outputs/chart_1_discount_rate.png" width="100%" alt="Discount rate by week"></picture>

## What we can and can't say

- **The drop is small but probably real.** Shuffling the weeks at random matched it in 167 of 10,000 tries.
- **It could be the season.** There is only one year of data, so we can't compare with the same weeks a year earlier.
- **We see the discounts, not the reason for them.** The store may have planned this or not.

**What a pricing team could check:** whether the fruit promotions were meant to end, and whether last year looked the same.

<a href="newsletter.pdf"><img src="../design/pictures/5-pricing-newsletter.png" width="100%" alt="Read the full story as a newsletter"></a>

## How the SQL works

1. `create_table` and `check_the_data` load purchases and products.
2. `small_tables` keeps the two periods, works out the shelf price before discounts, and totals the store for each period.
3. `main_query` keeps the first row for each product in each basket by week, joins the product details and the store totals, and shows how many points each department moved the store's discount rate.
4. `drill_down` does the same inside produce.

No product repeats within a basket, so keeping the first row is a safeguard and removes nothing.

<details>
<summary><b>See the main query</b></summary>

```sql
SELECT COALESCE(p.department, 'UNKNOWN') AS department,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN t.shelf_value / s.store_shelf_value END) AS DECIMAL(10, 4)), 1) AS share_of_sales_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'start' THEN t.discount END)
                  / NULLIF(SUM(CASE WHEN t.period = 'start' THEN t.shelf_value END), 0) AS DECIMAL(10, 4)), 1) AS discount_start_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN t.discount END)
                  / NULLIF(SUM(CASE WHEN t.period = 'end' THEN t.shelf_value END), 0) AS DECIMAL(10, 4)), 1) AS discount_end_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN 1 ELSE -1 END * t.discount / s.store_shelf_value) AS DECIMAL(10, 4)), 2) AS points_moved
FROM (
    SELECT basket_id, product_id, week, period, shelf_value, discount,
           ROW_NUMBER() OVER (PARTITION BY basket_id, product_id ORDER BY week) AS row_num
    FROM purchases_marked
) t
LEFT JOIN products p
  ON p.product_id = t.product_id
LEFT JOIN store_totals s
  ON s.period = t.period
WHERE t.row_num = 1
GROUP BY COALESCE(p.department, 'UNKNOWN')
ORDER BY points_moved
LIMIT 5;
```

</details>

## How the Python works

It repeats the calculation in pandas and stops if the SQL disagrees or the departments don't add up to the whole. Then it shuffles the weeks 10,000 times to see how often luck gives a drop this big.

Data: 1.47 million grocery purchases by 2,469 households. See [data/SOURCE.md](data/SOURCE.md).

---

[Previous: Risk projections](../4-risk-projections) · [All five](../README.md)
