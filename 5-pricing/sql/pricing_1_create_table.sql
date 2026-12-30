CREATE TABLE transactions (
    line_id            INTEGER PRIMARY KEY,
    week               INTEGER,
    basket_id          VARCHAR(20),
    product_id         VARCHAR(12),
    quantity           INTEGER,
    sales_value        DECIMAL(9, 2),
    retail_disc        DECIMAL(9, 2),
    coupon_match_disc  DECIMAL(9, 2)
);

CREATE TABLE products (
    product_id         VARCHAR(12) PRIMARY KEY,
    department         VARCHAR(20),
    product_category   VARCHAR(40)
);
