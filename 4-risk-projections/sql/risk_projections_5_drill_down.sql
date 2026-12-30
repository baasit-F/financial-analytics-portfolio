SELECT s.bank_size,
       COUNT(*) AS failed_banks,
       ROUND(100.0 * SUM(f.estimated_loss_usd) / SUM(f.total_assets_usd), 1) AS loss_pct_of_assets,
       ROUND(SUM(f.estimated_loss_usd) / 1000000000.0, 1) AS total_loss_billions
FROM (
    SELECT fdic_id, date, year, total_assets_usd, estimated_loss_usd,
           ROW_NUMBER() OVER (PARTITION BY fdic_id ORDER BY date) AS row_num
    FROM failures
) f
LEFT JOIN bank_sizes s
  ON f.total_assets_usd >= s.from_assets
 AND f.total_assets_usd < s.to_assets
WHERE f.row_num = 1
  AND f.year >= 2008
GROUP BY s.bank_size
ORDER BY s.bank_size;
