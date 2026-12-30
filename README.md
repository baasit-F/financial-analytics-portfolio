<img src="design/pictures/banner.png" width="100%" alt="Five strange numbers. What’s behind them? Root cause analysis with SQL and Python, on real public data.">

# Five financial analytics projects

Each project starts with a number that looks wrong and works back to the reason. Pick a story.

<a href="1-income-verification"><img src="design/pictures/1-income-verification.png" width="100%" alt="17 vs 6 loans late in every 1,000. The 17 had their income checked, the 6 didn't. Two grids of 1,000 dots show the late loans."></a>

**Why did loans with verified income go late more often?**<br>
Partly because riskier loans were checked more. The rest is unexplained.

[Findings](1-income-verification) · [Newsletter](1-income-verification/newsletter.pdf) · [SQL](1-income-verification/sql/income_verification_4_main_query.sql) · [Python](1-income-verification/python/income_verification_analysis.py)

<br>

<a href="2-customer-validation"><img src="design/pictures/2-customer-validation.png" width="100%" alt="23 of 49 people with good credit were turned down when something couldn't be verified. Mortgage study published in 1996."></a>

**Were applicants rejected for missing proof, or for weaker credit?**<br>
Missing proof goes with rejection even when credit is good. The data is old, from a study published in 1996.

[Findings](2-customer-validation) · [Newsletter](2-customer-validation/newsletter.pdf) · [SQL](2-customer-validation/sql/customer_validation_4_main_query.sql) · [Python](2-customer-validation/python/customer_validation_analysis.py)

<br>

<a href="3-fraud-analysis"><img src="design/pictures/3-fraud-analysis.png" width="100%" alt="2 in 3 confirmed frauds had a price under a tenth of normal, or over ten times it. Dots show fine reports close to the normal price and frauds far from it."></a>

**What do confirmed fraud reports have in common?**<br>
A price far from normal for the product, in two thirds of cases.

[Findings](3-fraud-analysis) · [Newsletter](3-fraud-analysis/newsletter.pdf) · [SQL](3-fraud-analysis/sql/fraud_analysis_4_main_query.sql) · [Python](3-fraud-analysis/python/fraud_analysis.py)

<br>

<a href="4-risk-projections"><img src="design/pictures/4-risk-projections.png" width="100%" alt="4 is more than 140: four bank failures in 2023 cost more than all 140 in 2009. Two were giants. Circles show the size of each bank."></a>

**Why did a few bank failures in 2023 cost more than 140 in 2009?**<br>
The banks were far bigger.

[Findings](4-risk-projections) · [Newsletter](4-risk-projections/newsletter.pdf) · [SQL](4-risk-projections/sql/risk_projections_4_main_query.sql) · [Python](4-risk-projections/python/risk_projections_analysis.py)

<br>

<a href="5-pricing"><img src="design/pictures/5-pricing.png" width="100%" alt="3.5% off: grapes ended the year barely discounted. They started it 24.8% off. Two bunches of grapes show the change."></a>

**Why did shoppers get smaller discounts by the end of the year?**<br>
Produce, above all grapes and berries, explains over a third of it.

[Findings](5-pricing) · [Newsletter](5-pricing/newsletter.pdf) · [SQL](5-pricing/sql/pricing_4_main_query.sql) · [Python](5-pricing/python/pricing_analysis.py)

<br>

<a href="1-income-verification/newsletter.pdf"><img src="design/pictures/newsletters.png" width="100%" alt="Read them as newsletters: five one-page stories. Opens the first."></a>

<a href="slides/five-projects-slides.pdf"><img src="design/pictures/slides.png" width="100%" alt="Or flip through the slides: 19 slides covering all five projects."></a>

## How each project is built

1. **Data:** a real public data set you can download, with its source and license.
2. **SQL:** numbered files, run in order. The queries give the same results in SQLite and PostgreSQL.
3. **Python:** one script that checks the SQL and goes a step further.
4. **Findings:** the cause, the limits and what to do next.

Each newsletter ends with how AI was used and how well it worked.

<details>
<summary><b>Run it yourself</b></summary>

```
pip install -r requirements.txt
python run_sql.py 1-income-verification
python 1-income-verification/python/income_verification_analysis.py
```

Leave off the project name in the second command to run all five sets of SQL.

</details>

<details>
<summary><b>What is in each folder</b></summary>

- `README.md`: the findings on one page
- `newsletter.pdf`: the same story laid out like a newsletter, ending with how AI was used
- `index.html`: the newsletter as a web page
- `data`: the data file, with `SOURCE.md` saying where it came from, its license and what was changed
- `sql`: numbered files, run in order
- `python`: one script that checks the SQL and goes a step further
- `outputs`: the charts it makes, for light and dark screens

The `design` folder holds the pictures and fonts. `python design/make_pictures.py` draws the project pictures from the data.

</details>

<details>
<summary><b>Data and font licenses</b></summary>

Each data set keeps its own license, listed in its `SOURCE.md`. All five allow sharing with credit. The fonts are Archivo and Source Serif, under the SIL Open Font License in `design/fonts`.

</details>
