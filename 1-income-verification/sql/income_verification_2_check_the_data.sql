SELECT COUNT(*)                                                AS loans,
       COUNT(DISTINCT loan_id)                                 AS distinct_loans,
       SUM(CASE WHEN verified_income IS NULL THEN 1 ELSE 0 END) AS missing_income_check,
       SUM(CASE WHEN annual_income = 0 THEN 1 ELSE 0 END)       AS zero_income
FROM loans;

SELECT loan_status, COUNT(*) AS loans
FROM loans
GROUP BY loan_status
ORDER BY loans DESC;
