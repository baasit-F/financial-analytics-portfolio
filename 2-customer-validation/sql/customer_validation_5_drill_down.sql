SELECT CASE WHEN meets_credit_guidelines = 1 THEN 'Meets guidelines' ELSE 'Below guidelines' END AS credit_history,
       CASE WHEN info_unverified = 1 THEN 'Could not verify' ELSE 'Verified' END                 AS verification,
       COUNT(*)      AS applicants,
       SUM(rejected) AS rejections,
       ROUND(100.0 * SUM(rejected) / COUNT(*), 1) AS rejected_pct
FROM applications
WHERE meets_credit_guidelines IN (0, 1)
GROUP BY meets_credit_guidelines, info_unverified
ORDER BY credit_history, verification;
