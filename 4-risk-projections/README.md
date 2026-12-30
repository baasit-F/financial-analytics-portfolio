# Risk projections: why did a few bank failures in 2023 cost more than 140 in 2009?

The full story, laid out like a newsletter, is in `index.html`. GitHub shows the code of that file, so download the project to read it as a page.

These are losses from failed banks, not losses on consumer loans.

**Short answer:** size. The banks that failed in 2023 were about 87 times bigger on average, and that outweighed there being far fewer of them.

![Loss by year](outputs/chart_1_loss_by_year.png)

| Year | Failed banks | Average size | Share of assets lost | Total loss |
|---|---|---|---|---|
| 2009 | 140 | $1.2 billion | 15.2% | $25.8 billion |
| 2023 | 4 | $105.5 billion | 8.0% | $33.8 billion |

A fifth bank, Signature Bank, also failed in 2023. The FDIC has no loss estimate for it yet, so it is left out and the 2023 total is too low.

## Finding the cause

Changing one part at a time, starting from 2009's $25.8 billion:

1. **Fewer failures:** the cost falls to $0.7 billion.
2. **Much bigger banks:** it rises to $64.1 billion.
3. **A smaller share lost:** it comes down to $33.8 billion.

![Loss rate by size](outputs/chart_2_loss_rate_by_size.png)

## What a coming year could cost

Replaying 2001 to 2025 at random gives these results:

- **A middle year:** about $0.4 billion.
- **One year in ten:** $16 billion or more.
- **One year in twenty:** $26 billion or more.

**This kind of projection can fail badly.** The same method, using only 1993 to 2007, never produced a year above $3.1 billion in 20,000 tries. The next three years really cost $17.7, $25.8 and $15.8 billion. History can't warn about something it hasn't seen, so a risk team should add its own worst case.

Dollars are not adjusted for inflation.

## How the SQL works

1. `create_table` and `check_the_data` load the list and find failures with no loss estimate.
2. `small_tables` keeps the failures with a size and a loss estimate, counts the ones without an estimate by year, and sets up the size groups.
3. `main_query` keeps the first row for each FDIC record by date, joins the size group by range and the missing estimates by year, and splits each year's cost into how many banks failed, how big they were and what share was lost.
4. `drill_down` gives the loss rate by size of bank.

No FDIC record number repeats, so keeping the first row is a safeguard and removes nothing.

## How the Python works

It repeats the split in pandas and stops if the SQL disagrees. For the projection it makes up 20,000 years: each one borrows a real year's number of failures, then picks that many real failed banks at random and adds up their losses.

Data: every US bank failure on the FDIC's list. See [data/SOURCE.md](data/SOURCE.md).
