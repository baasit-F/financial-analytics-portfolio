SELECT COUNT(*) AS salespeople_with_fraud,
       SUM(f.fraud_reports) AS fraud_reports,
       MAX(f.fraud_reports) AS most_by_one_person,
       ROUND(100.0 * SUM(CASE WHEN f.person_rank <= 20 THEN f.fraud_reports ELSE 0 END)
                   / SUM(f.fraud_reports), 1) AS top_20_people_pct
FROM (
    SELECT salesperson, fraud_reports,
           ROW_NUMBER() OVER (ORDER BY fraud_reports DESC, salesperson) AS person_rank
    FROM fraud_by_person
) f;
