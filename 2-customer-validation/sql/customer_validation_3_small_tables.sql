CREATE TABLE applications_marked AS
SELECT application_id,
       CASE WHEN info_unverified = 1 THEN 'Could not verify' ELSE 'Verified' END AS verification,
       CASE WHEN meets_credit_guidelines = 1 THEN 'Meets guidelines' ELSE 'Below guidelines' END AS credit_history,
       rejected
FROM applications
WHERE meets_credit_guidelines IN (0, 1);

CREATE TABLE applicants_by_credit AS
SELECT verification, credit_history, COUNT(DISTINCT application_id) AS applicants
FROM applications_marked
GROUP BY verification, credit_history;

CREATE TABLE credit_mix AS
SELECT credit_history, COUNT(DISTINCT application_id) AS all_applicants
FROM applications_marked
GROUP BY credit_history;
