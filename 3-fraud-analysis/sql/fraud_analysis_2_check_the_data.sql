SELECT COUNT(*)                                             AS reports,
       COUNT(DISTINCT salesperson)                          AS salespeople,
       COUNT(DISTINCT product)                              AS products,
       SUM(CASE WHEN quantity    IS NULL THEN 1 ELSE 0 END) AS missing_quantity,
       SUM(CASE WHEN total_value IS NULL THEN 1 ELSE 0 END) AS missing_value
FROM sales_reports;

SELECT inspection, COUNT(*) AS reports
FROM sales_reports
GROUP BY inspection
ORDER BY reports DESC;
