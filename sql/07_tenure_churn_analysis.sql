USE customer_churn_db;

SELECT
    CASE
        WHEN tenure <= 12 THEN 'New (0-12 months)'
        WHEN tenure <= 24 THEN 'Early (13-24 months)'
        WHEN tenure <= 48 THEN 'Mid-term (25-48 months)'
        ELSE 'Long-term (49-72 months)'
    END AS tenure_group,

    COUNT(*) AS total_customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS churned_customers,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate

FROM customers
GROUP BY tenure_group
ORDER BY
    CASE tenure_group
        WHEN 'New (0-12 months)' THEN 1
        WHEN 'Early (13-24 months)' THEN 2
        WHEN 'Mid-term (25-48 months)' THEN 3
        ELSE 4
    END;