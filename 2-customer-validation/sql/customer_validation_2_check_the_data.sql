SELECT COUNT(*)                       AS applications,
       COUNT(DISTINCT application_id) AS distinct_applications,
       SUM(info_unverified)           AS could_not_verify,
       SUM(rejected)                  AS rejected
FROM applications;

SELECT meets_credit_guidelines, COUNT(*) AS applications
FROM applications
GROUP BY meets_credit_guidelines
ORDER BY meets_credit_guidelines;
