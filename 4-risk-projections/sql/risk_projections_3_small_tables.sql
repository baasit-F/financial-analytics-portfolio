CREATE TABLE failures AS
SELECT fdic_id, name, date, year, total_assets_usd, estimated_loss_usd
FROM bank_failures
WHERE resolution = 'failure'
  AND total_assets_usd IS NOT NULL
  AND estimated_loss_usd IS NOT NULL;

CREATE TABLE no_loss_estimate AS
SELECT year, COUNT(*) AS banks
FROM bank_failures
WHERE resolution = 'failure'
  AND estimated_loss_usd IS NULL
GROUP BY year;

CREATE TABLE bank_sizes (
    bank_size    VARCHAR(40),
    from_assets  DECIMAL(18, 0),
    to_assets    DECIMAL(18, 0)
);

INSERT INTO bank_sizes VALUES
    ('1. Under $100 million',          0,            100000000),
    ('2. $100 million to $1 billion',  100000000,    1000000000),
    ('3. $1 to $10 billion',           1000000000,   10000000000),
    ('4. $10 billion and up',          10000000000,  999999999999999);
