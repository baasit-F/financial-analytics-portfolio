CREATE TABLE unit_prices AS
SELECT report_id, salesperson, product, inspection,
       total_value * 1.0 / quantity AS unit_price
FROM sales_reports
WHERE quantity > 0
  AND total_value > 0;

CREATE TABLE normal_prices AS
SELECT product, AVG(unit_price) AS normal_unit_price
FROM (
    SELECT product, unit_price,
           ROW_NUMBER() OVER (PARTITION BY product ORDER BY unit_price) AS place_in_line,
           COUNT(*) OVER (PARTITION BY product) AS prices_in_line
    FROM unit_prices
) p
WHERE place_in_line BETWEEN prices_in_line / 2.0 AND prices_in_line / 2.0 + 1
GROUP BY product;

CREATE TABLE price_groups (
    price_group  VARCHAR(40),
    over_times   DECIMAL(12, 2),
    up_to_times  DECIMAL(12, 2)
);

INSERT INTO price_groups VALUES
    ('1. Under a tenth of normal',    0,    0.1),
    ('2. A tenth to half of normal',  0.1,  0.5),
    ('3. Close to normal',            0.5,  2),
    ('4. 2 to 10 times normal',       2,    10),
    ('5. Over 10 times normal',       10,   999999999);

CREATE TABLE fraud_by_person AS
SELECT salesperson, COUNT(*) AS fraud_reports
FROM sales_reports
WHERE inspection = 'fraud'
GROUP BY salesperson;
