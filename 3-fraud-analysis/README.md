# Fraud analysis: what do confirmed fraud reports have in common?

The full story, laid out like a newsletter, is in `index.html`. GitHub shows the code of that file, so download the project to read it as a page.

**Short answer:** a strange price. 851 of the 1,270 confirmed frauds had a unit price under a tenth of normal for that product, or over ten times normal. An odd price is a strong sign of fraud. It isn't proof of what caused it.

![Fraud by price](outputs/chart_1_fraud_by_price.png)

## What else the data shows

- **It isn't a few bad sellers.** 692 salespeople had at least one confirmed fraud, and the top 20 account for 18% of it.
- **A simple rule works fairly well.** Flagging prices ten times too high or too low catches 67% of known fraud, and 69% of its flags are right.
- **There is a clear next step.** 2,375 reports with prices that extreme have never been inspected. They are listed in [reports_to_inspect_next.csv](outputs/reports_to_inspect_next.csv), biggest gap in money first.

![Rule test](outputs/chart_2_rule_test.png)

## What we can and can't say

- **Inspected reports may not be typical.** Inspectors chose what to check, so the fraud rate elsewhere could be lower.
- **There are no dates.** This data can't show whether fraud is rising or falling.
- **An odd price can be a typing mistake.** 379 inspected reports with extreme prices were fine.

## How the SQL works

1. `create_table` and `check_the_data` load the reports and count the blanks.
2. `small_tables` works out unit prices, finds each product's middle price, and sets up the five price groups.
3. `main_query` keeps one row per report, joins the normal price by product, then joins the price group by range, and counts fraud in each group.
4. `drill_down` checks how much fraud comes from the top 20 salespeople.

This data has no dates, so rows are ordered by report number. No report number repeats, so keeping the first row is a safeguard and removes nothing.

## How the Python works

It repeats the price groups in pandas and stops if the SQL disagrees. Then it tries six versions of the price rule and shows what each one catches and how often it is right.

Data: 401,146 sales reports from an unnamed company. See [data/SOURCE.md](data/SOURCE.md).
