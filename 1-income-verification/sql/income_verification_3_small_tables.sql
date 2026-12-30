CREATE TABLE loans_marked AS
SELECT loan_id,
       issue_date,
       verified_income,
       CASE WHEN grade IN ('E', 'F', 'G') THEN 'E-G' ELSE grade END AS risk_grade,
       CASE WHEN loan_status IN ('Late (16-30 days)', 'Late (31-120 days)', 'Charged Off')
            THEN 1 ELSE 0 END AS is_late
FROM loans;

CREATE TABLE late_by_grade AS
SELECT verified_income,
       risk_grade,
       COUNT(DISTINCT loan_id) AS loans,
       COUNT(DISTINCT CASE WHEN is_late = 1 THEN loan_id END) AS late_loans
FROM loans_marked
GROUP BY verified_income, risk_grade;

CREATE TABLE grade_mix AS
SELECT risk_grade, COUNT(DISTINCT loan_id) AS all_loans
FROM loans_marked
GROUP BY risk_grade;
