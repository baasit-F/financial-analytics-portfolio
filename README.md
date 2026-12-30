# Five financial analytics projects

Each project asks why something happened in real public data, and follows the same order: data, SQL, Python, slides.

| Project | The question | What the data shows |
|---|---|---|
| [1. Income verification](1-income-verification) | Why did loans with verified income go late more often? | Partly because riskier loans were checked more. The rest is unexplained. |
| [2. Customer validation](2-customer-validation) | Were applicants rejected for missing proof, or for weaker credit? | Missing proof goes with rejection even when credit is good. The data is old, from a study published in 1996. |
| [3. Fraud analysis](3-fraud-analysis) | What do confirmed fraud reports have in common? | A price far from normal for the product, in two thirds of cases. |
| [4. Risk projections](4-risk-projections) | Why did a few bank failures in 2023 cost more than 140 in 2009? | The banks were far bigger. |
| [5. Pricing](5-pricing) | Why did shoppers get smaller discounts by the end of the year? | Produce, above all grapes and berries, explains over a third of it. |

**Slides:** [all five projects in one deck](slides/five-projects-slides.pdf)

## What is in each folder

- `README.md`: the findings on one page
- `index.html`: the same story laid out like a newsletter, ending with how AI was used
- `data`: the data file, with `SOURCE.md` saying where it came from, its license and what was changed
- `sql`: numbered files, run in order
- `python`: one script that checks the SQL and goes a step further
- `outputs`: the charts it makes

## Run it

```
pip install -r requirements.txt
python run_sql.py 1-income-verification
python 1-income-verification/python/income_verification_analysis.py
```

Leave off the project name in the first command to run all five sets of SQL. The queries give the same results in SQLite and PostgreSQL.

## Data licenses

Each data set keeps its own license, listed in its `SOURCE.md`. All five allow sharing with credit.
