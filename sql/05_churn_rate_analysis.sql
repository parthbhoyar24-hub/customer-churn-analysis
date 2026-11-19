USE customer_churn_db;

SELECT
    Churn,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 2)
        AS percentage
FROM customers
GROUP BY Churn;