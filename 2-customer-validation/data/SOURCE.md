# Where this data comes from

- **What it is:** 1,989 real mortgage applications in the Boston area. The study behind it was published in 1996, so this is old data.
- **File:** `applications.csv`, one row per application.
- **Published by:** the `wooldridge` R package, as `loanapp`: https://github.com/JustinMShea/wooldridge
- **Original source:** Hunter and Walker (1996), using data first gathered by researchers at the Federal Reserve Bank of Boston.
- **License:** GPL-3 (copy in this folder), which allows sharing with credit.
- **Changes made:** converted to CSV, numbered the rows, gave the columns plain names, rounded to three decimals, and kept 19 of the 59 columns.
  The columns on race, sex, marital status and neighborhood are left out because this project doesn't use them.
- **Good to know:** `666` and `999` are codes for "not recorded", not real values.
