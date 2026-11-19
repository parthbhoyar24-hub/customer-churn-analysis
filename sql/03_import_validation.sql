USE customer_churn_db;

SELECT COUNT(*) AS total_customers
FROM customers;

SELECT * FROM customers LIMIT 10;

DESCRIBE customers;

--  Check duplicate customer IDs
SELECT customerID, COUNT(*) AS id_count
FROM customers
GROUP BY customerID
HAVING COUNT(*) > 1;