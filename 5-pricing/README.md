# Pricing: why did shoppers get smaller discounts by the end of the year?

The full story, laid out like a newsletter, is in `index.html`. GitHub shows the code of that file, so download the project to read it as a page.

**Short answer:** discounts slipped from 14.8% to 14.2% of shelf prices. Produce is 6% of sales but over a third of that drop. The biggest falls inside produce were in grapes and berries.

![Points by department](outputs/chart_2_departments.png)

## Finding the cause

- **Grapes:** 24.8% off in the first 13 weeks, 3.5% off in weeks 40 to 52.
- **Berries:** 18.0% off at the start, 4.0% off at the end.
- **Grocery:** it moved the rate most, but it is half of all sales and its own discount barely changed.

![Discount rate by week](outputs/chart_1_discount_rate.png)

## What we can and can't say

- **The drop is small but probably real.** Shuffling the weeks at random matched it in 167 of 10,000 tries.
- **It could be the season.** There is only one year of data, so we can't compare with the same weeks a year earlier.
- **We see the discounts, not the reason for them.** The store may have planned this or not.

**What a pricing team could check:** whether the fruit promotions were meant to end, and whether last year looked the same.

## How the SQL works

1. `create_table` and `check_the_data` load purchases and products.
2. `small_tables` keeps the two periods, works out the shelf price before discounts, and totals the store for each period.
3. `main_query` keeps the first row for each product in each basket by week, joins the product details and the store totals, and shows how many points each department moved the store's discount rate.
4. `drill_down` does the same inside produce.

No product repeats within a basket, so keeping the first row is a safeguard and removes nothing.

## How the Python works

It repeats the calculation in pandas and stops if the SQL disagrees or the departments don't add up to the whole. Then it shuffles the weeks 10,000 times to see how often luck gives a drop this big.

Data: 1.47 million grocery purchases by 2,469 households. See [data/SOURCE.md](data/SOURCE.md).
