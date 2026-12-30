CREATE TABLE applications (
    application_id            INTEGER PRIMARY KEY,
    rejected                  INTEGER,
    info_unverified           INTEGER,
    meets_credit_guidelines   INTEGER,
    debt_pct_of_income        DECIMAL(6, 2),
    self_employed             INTEGER
);
