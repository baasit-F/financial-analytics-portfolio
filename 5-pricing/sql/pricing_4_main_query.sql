SELECT COALESCE(p.department, 'UNKNOWN') AS department,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN t.shelf_value / s.store_shelf_value END) AS DECIMAL(10, 4)), 1) AS share_of_sales_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'start' THEN t.discount END)
                  / NULLIF(SUM(CASE WHEN t.period = 'start' THEN t.shelf_value END), 0) AS DECIMAL(10, 4)), 1) AS discount_start_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN t.discount END)
                  / NULLIF(SUM(CASE WHEN t.period = 'end' THEN t.shelf_value END), 0) AS DECIMAL(10, 4)), 1) AS discount_end_pct,
       ROUND(CAST(100.0 * SUM(CASE WHEN t.period = 'end' THEN 1 ELSE -1 END * t.discount / s.store_shelf_value) AS DECIMAL(10, 4)), 2) AS points_moved
FROM (
    SELECT basket_id, product_id, week, period, shelf_value, discount,
           ROW_NUMBER() OVER (PARTITION BY basket_id, product_id ORDER BY week) AS row_num
    FROM purchases_marked
) t
LEFT JOIN products p
  ON p.product_id = t.product_id
LEFT JOIN store_totals s
  ON s.period = t.period
WHERE t.row_num = 1
GROUP BY COALESCE(p.department, 'UNKNOWN')
ORDER BY points_moved
LIMIT 5;
