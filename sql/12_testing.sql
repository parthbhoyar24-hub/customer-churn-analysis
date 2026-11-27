USE customer_churn_db;

-- Test 1: Total customer count
SELECT COUNT(*) AS Total_Customers
FROM customers;

-- Test 2: Churn distribution
SELECT Churn, COUNT(*) AS Customer_Count
FROM customers
GROUP BY Churn;

-- Test 3: Contract-wise churn validation
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    ROUND(AVG(Churn = 'Yes') * 100, 2) AS Churn_Rate
FROM customers
GROUP BY Contract;

-- Test 4: Internet service-wise churn validation
SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    ROUND(AVG(Churn = 'Yes') * 100, 2) AS Churn_Rate
FROM customers
GROUP BY InternetService;