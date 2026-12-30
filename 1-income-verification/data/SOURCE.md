# Where this data comes from

- **What it is:** 10,000 real personal loans issued through LendingClub in January, February and March 2018.
- **File:** `loans.csv`, one row per loan, 55 columns plus two added here: a row number (`loan_id`) and `issue_date`, the first day of the issue month.
- **Published by:** OpenIntro, as the data set `loans_full_schema` in its open source R package: https://github.com/OpenIntroStat/openintro
- **Original source:** LendingClub's public loan data.
- **License:** the package is released under GPL-3 (copy in this folder), which allows sharing with credit.
- **Changes made:** converted from R format to CSV and added those two columns. No values were changed.
- **Good to know:** these are loans that were made, not applications, and they were only a few months old when the data was captured.
