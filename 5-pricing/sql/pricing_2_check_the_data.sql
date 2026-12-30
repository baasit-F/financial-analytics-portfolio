SELECT COUNT(*)                                             AS purchases,
       SUM(CASE WHEN t.sales_value = 0 THEN 1 ELSE 0 END)   AS zero_sales,
       SUM(CASE WHEN p.product_id IS NULL THEN 1 ELSE 0 END) AS no_product_details
FROM transactions AS t
LEFT JOIN products AS p ON p.product_id = t.product_id;

SELECT MIN(week) AS first_week, MAX(week) AS last_week FROM transactions;
