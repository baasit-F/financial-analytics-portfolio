SELECT p.product_category,
       ROUND(CAST(SUM(CASE WHEN t.period = 'start' THEN t.shelf_value ELSE 0 END) AS DECIMAL(12, 2)), 0) AS shelf_start,
       ROUND(CAST(SUM(CASE WHEN t.period = 'end' THEN t.shelf_value ELSE 0 END) AS DECIMAL(12, 2)), 0) AS shelf_end,
       ROUND(CAST(SUM(CASE WHEN t.period = 'start' THEN t.discount ELSE 0 END) AS DECIMAL(12, 2)), 0) AS discount_start,
       ROUND(CAST(SUM(CASE WHEN t.period = 'end' THEN t.discount ELSE 0 END) AS DECIMAL(12, 2)), 0) AS discount_end
FROM (
    SELECT basket_id, product_id, week, period, shelf_value, discount,
           ROW_NUMBER() OVER (PARTITION BY basket_id, product_id ORDER BY week) AS row_num
    FROM purchases_marked
) t
LEFT JOIN products p
  ON p.product_id = t.product_id
WHERE t.row_num = 1
  AND p.department = 'PRODUCE'
GROUP BY p.product_category
ORDER BY SUM(CASE WHEN t.period = 'end' THEN t.discount ELSE -t.discount END)
LIMIT 6;
