CREATE TABLE purchases_marked AS
SELECT basket_id, product_id, week,
       CASE WHEN week <= 13 THEN 'start' ELSE 'end' END AS period,
       sales_value + retail_disc + coupon_match_disc AS shelf_value,
       retail_disc + coupon_match_disc AS discount
FROM transactions
WHERE week <= 13
   OR week BETWEEN 40 AND 52;

CREATE TABLE store_totals AS
SELECT period, SUM(shelf_value) AS store_shelf_value
FROM purchases_marked
GROUP BY period;
