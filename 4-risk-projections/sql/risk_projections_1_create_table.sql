CREATE TABLE bank_failures (
    fdic_id              INTEGER,
    name                 VARCHAR(120),
    state                VARCHAR(2),
    date                 DATE,
    year                 INTEGER,
    resolution           VARCHAR(12),
    total_assets_usd     DECIMAL(18, 0),
    estimated_loss_usd   DECIMAL(18, 0)
);
