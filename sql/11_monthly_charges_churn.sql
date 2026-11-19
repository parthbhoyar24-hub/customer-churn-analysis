USE customer_churn_db;

WITH customer_groups AS (
    SELECT
        MonthlyCharges,
        Churn,
        NTILE(3) OVER (ORDER BY MonthlyCharges) AS charge_group
    FROM customers
)

SELECT
    CASE
        WHEN charge_group = 1 THEN 'Low Charges'
        WHEN charge_group = 2 THEN 'Medium Charges'
        ELSE 'High Charges'
    END AS monthly_charge_category,

    COUNT(*) AS total_customers,

    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS churned_customers,

    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS churn_rate

FROM customer_groups
GROUP BY charge_group
ORDER BY charge_group;