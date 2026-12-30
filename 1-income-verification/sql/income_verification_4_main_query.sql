SELECT l.verified_income,
       COUNT(*) AS loans,
       SUM(l.is_late) AS late_loans,
       ROUND(100.0 * SUM(l.is_late) / COUNT(*), 2) AS actual_late_pct,
       ROUND(100.0 * SUM(1.0 * l.is_late * m.all_loans / g.loans)
                   / SUM(1.0 * m.all_loans / g.loans), 2) AS same_mix_late_pct
FROM (
    SELECT loan_id, issue_date, verified_income, risk_grade, is_late,
           ROW_NUMBER() OVER (PARTITION BY loan_id ORDER BY issue_date) AS row_num
    FROM loans_marked
) l
LEFT JOIN late_by_grade g
  ON g.verified_income = l.verified_income
 AND g.risk_grade = l.risk_grade
LEFT JOIN grade_mix m
  ON m.risk_grade = l.risk_grade
WHERE l.row_num = 1
GROUP BY l.verified_income
ORDER BY actual_late_pct;
