# Where this data comes from

- **What it is:** 1,469,307 real grocery purchases by 2,469 households over one year, from the Complete Journey study by 84.51°.
- **Files:** `transactions.csv.gz` (one row per item bought, compressed; Python and most databases open it directly) and `products.csv`.
- **Published by:** the R package `completejourney`: https://github.com/bradleyboehmke/completejourney
- **License:** CC0, which allows sharing freely.
- **Changes made:** converted to CSV, numbered the rows, rounded dollars to the cent, and left out the purchase time and a few product columns.
- **Good to know:** these are frequent shoppers at one retailer, not a sample of all shoppers.
