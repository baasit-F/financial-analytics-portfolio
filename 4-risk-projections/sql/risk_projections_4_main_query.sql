SELECT f.year,
       COUNT(*) AS failed_banks,
       SUM(CASE WHEN s.from_assets = 10000000000 THEN 1 ELSE 0 END) AS banks_over_10_billion,
       ROUND(SUM(f.total_assets_usd) / 1000000000.0 / COUNT(*), 1) AS average_size_billions,
       ROUND(100.0 * SUM(f.estimated_loss_usd) / SUM(f.total_assets_usd), 1) AS loss_pct_of_assets,
       ROUND(SUM(f.estimated_loss_usd) / 1000000000.0, 1) AS total_loss_billions,
       COALESCE(MAX(n.banks), 0) AS left_out_no_estimate
FROM (
    SELECT fdic_id, date, year, total_assets_usd, estimated_loss_usd,
           ROW_NUMBER() OVER (PARTITION BY fdic_id ORDER BY date) AS row_num
    FROM failures
) f
LEFT JOIN bank_sizes s
  ON f.total_assets_usd >= s.from_assets
 AND f.total_assets_usd < s.to_assets
LEFT JOIN no_loss_estimate n
  ON n.year = f.year
WHERE f.row_num = 1
  AND f.year IN (2009, 2023)
GROUP BY f.year
ORDER BY f.year;
