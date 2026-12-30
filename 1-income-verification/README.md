# Income verification: why did loans with verified income go late more often?

The full story, laid out like a newsletter, is in `index.html`. GitHub shows the code of that file, so download the project to read it as a page.

**Short answer:** partly because riskier loans were checked more. Risk grade explains only part of the gap, and this data can't say what explains the rest.

![Late rates by income check](outputs/chart_1_late_rates.png)

| Income check | Loans | Late | Actual late rate | With the same mix of grades |
|---|---|---|---|---|
| Not Verified | 3,594 | 22 | 0.61% | 0.79% |
| Source Verified | 4,116 | 49 | 1.19% | 1.19% |
| Verified | 2,290 | 40 | 1.75% | 1.61% |

## What we can and can't say

- **Checking income doesn't cause late payment here.** The lender chose which loans to check, so checked loans were different from the start.
- **The gap left over is unlikely to be luck.** Something other than grade is involved, such as why a loan was picked for a check.
- **The numbers are small.** Only 111 of 10,000 loans were late, and the loans were still new when the data was captured.

## How the SQL works

1. `create_table` makes the loans table, and `check_the_data` counts rows, blanks and loan statuses.
2. `small_tables` marks each loan late or not, then counts loans by income check and grade, and by grade overall. The few E, F and G loans are grouped.
3. `main_query` keeps the first row for each loan by date, so a repeated loan can only count once. It then joins the counts, on both income check and grade, and shows the actual late rate next to the rate with the same mix of grades.

This file has no repeated loans, so keeping the first row is a safeguard and removes nothing.

## How the Python works

It repeats the calculation in pandas and stops if the SQL disagrees. Then it tests for luck: it shuffles the income check labels among loans of the same grade 5,000 times. Only 5 of those shuffles made a gap as big as the real one.

Data: 10,000 LendingClub loans from early 2018. See [data/SOURCE.md](data/SOURCE.md).
