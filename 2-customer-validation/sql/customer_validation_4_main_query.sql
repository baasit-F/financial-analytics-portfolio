SELECT a.verification,
       COUNT(*) AS applicants,
       SUM(a.rejected) AS rejections,
       ROUND(100.0 * SUM(a.rejected) / COUNT(*), 1) AS actual_rejected_pct,
       ROUND(100.0 * SUM(1.0 * a.rejected * m.all_applicants / c.applicants)
                   / SUM(1.0 * m.all_applicants / c.applicants), 1) AS same_credit_rejected_pct
FROM (
    SELECT application_id, verification, credit_history, rejected,
           ROW_NUMBER() OVER (PARTITION BY application_id ORDER BY application_id) AS row_num
    FROM applications_marked
) a
LEFT JOIN applicants_by_credit c
  ON c.verification = a.verification
 AND c.credit_history = a.credit_history
LEFT JOIN credit_mix m
  ON m.credit_history = a.credit_history
WHERE a.row_num = 1
GROUP BY a.verification
ORDER BY actual_rejected_pct;
