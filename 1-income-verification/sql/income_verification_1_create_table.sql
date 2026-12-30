CREATE TABLE loans (
    loan_id          INTEGER,
    issue_date       DATE,
    verified_income  VARCHAR(20),
    grade            VARCHAR(1),
    loan_amount      INTEGER,
    term             INTEGER,
    interest_rate    DECIMAL(5, 2),
    annual_income    DECIMAL(12, 2),
    loan_status      VARCHAR(20)
);
