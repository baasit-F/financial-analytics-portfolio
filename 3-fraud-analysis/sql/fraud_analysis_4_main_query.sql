SELECT g.price_group,
       COUNT(*) AS inspected_reports,
       SUM(CASE WHEN r.inspection = 'fraud' THEN 1 ELSE 0 END) AS fraud_reports,
       ROUND(100.0 * SUM(CASE WHEN r.inspection = 'fraud' THEN 1 ELSE 0 END) / COUNT(*), 1) AS fraud_pct
FROM (
    SELECT report_id, product, inspection, unit_price,
           ROW_NUMBER() OVER (PARTITION BY report_id ORDER BY report_id) AS row_num
    FROM unit_prices
    WHERE inspection IN ('ok', 'fraud')
) r
LEFT JOIN normal_prices n
  ON n.product = r.product
LEFT JOIN price_groups g
  ON r.unit_price / n.normal_unit_price > g.over_times
 AND r.unit_price / n.normal_unit_price <= g.up_to_times
WHERE r.row_num = 1
GROUP BY g.price_group
ORDER BY g.price_group;
