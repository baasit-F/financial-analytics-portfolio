CREATE TABLE sales_reports (
    report_id     INTEGER PRIMARY KEY,
    salesperson   VARCHAR(10),
    product       VARCHAR(10),
    quantity      INTEGER,
    total_value   DECIMAL(14, 2),
    inspection    VARCHAR(10)
);
