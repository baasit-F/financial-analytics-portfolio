SELECT COUNT(*)                                                    AS failures_since_1986,
       SUM(CASE WHEN estimated_loss_usd IS NULL THEN 1 ELSE 0 END) AS no_loss_estimate,
       SUM(CASE WHEN total_assets_usd   IS NULL THEN 1 ELSE 0 END) AS no_asset_figure
FROM bank_failures
WHERE resolution = 'failure' AND year >= 1986;

SELECT name, year, total_assets_usd
FROM bank_failures
WHERE resolution = 'failure' AND year >= 2008 AND estimated_loss_usd IS NULL
ORDER BY total_assets_usd DESC;
