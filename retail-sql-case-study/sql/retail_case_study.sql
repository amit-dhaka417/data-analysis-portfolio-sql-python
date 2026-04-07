
CREATE DATABASE case_study;

USE case_study;

######## Data Cleaning

ALTER TABLE sales_transaction
CHANGE COLUMN `ï»¿TransactionID` `TransactionID` VARCHAR(255);

# 1. Remove Duplicate Transactions

SELECT TransactionID, count(*) FROM sales_transaction
GROUP BY TransactionID
HAVING COUNT(*) > 1;

# selecting only distinct entries 

CREATE TABLE sales_transaction_nodupe AS
SELECT DISTINCT * FROM sales_transaction;

SELECT *
FROM sales_transaction_nodupe;

SELECT *
FROM sales_transaction;

# DELETING table with duplicates
 
DROP TABLE sales_transaction;

#renaming table with distinct table to original table 

ALTER TABLE sales_transaction_nodupe 
RENAME TO sales_transaction;

SELECT * FROM sales_transaction;

# 2. Identify and Fix Incorrect Prices in Sales Transactions

ALTER TABLE customer_profiles
CHANGE COLUMN `ï»¿CustomerID` `CustomerID` VARCHAR(255);

ALTER TABLE product_inventory
CHANGE COLUMN `ï»¿ProductID` `ProductID` VARCHAR(255);

SELECT pi.productID, st.TransactionID, st.Price AS TransactionPrice, 
pi.Price AS InventoryPrice 
FROM sales_transaction st 
JOIN product_inventory pi ON st.ProductID = pi.ProductID 
WHERE st.Price <> pi.Price;

UPDATE sales_transaction st 
SET Price = ( SELECT pi.Price FROM product_inventory pi WHERE st.ProductID = pi.ProductID ) 
WHERE st.ProductID IN 
    (SELECT ProductID FROM product_inventory WHERE st.Price <> product_inventory.Price ); 

Select * from sales_transaction;

# 3. To identify nulls values in the dataset and then replace it by ‘Unknown’

SELECT count(*) from customer_profiles WHERE (location = "") OR (location IS NULL); 

UPDATE customer_profiles
SET Location = "Unknown" WHERE (Location IS NULL) OR (Location = "");

Select * from customer_profiles;

# 4. Last cleaning is CASTING to DATE in Sales_transaction

CREATE TABLE  sales_transaction_updated  AS
SELECT  *, CAST(TransactionDate AS DATE) AS TransactionDate_updated
FROM sales_transaction;

SELECT *
FROM sales_transaction_updated;

DROP TABLE sales_transaction;

ALTER TABLE sales_transaction_updated  RENAME TO sales_transaction;

SELECT * FROM sales_transaction;

######## EDA

# 5. Get a summary of total sales and quantities sold per product

SELECT ProductID, SUM(QuantityPurchased) AS TotalUnitsSold, SUM(Price * QuantityPurchased) AS TotalSales 
FROM sales_transaction
GROUP BY ProductID 
ORDER BY TotalSales DESC;

# 6. Customer Purchase Frequency

SELECT CustomerID, COUNT(*) AS NumberOfTransactions 
FROM sales_transaction
GROUP BY CustomerID 
ORDER BY NumberOfTransactions DESC;

# 7. Product Categories Performance

SELECT pi.Category, 
SUM(st.QuantityPurchased) AS TotalUnitsSold, 
SUM(st.Price * st.QuantityPurchased) AS TotalSales 
FROM sales_transaction st 
JOIN product_inventory pi ON st.ProductID = pi.ProductID 
GROUP BY pi.Category 
ORDER BY TotalSales DESC;

###### Detailed Analysis

# 1. Write a SQL query to find the top 10 products with the highest total sales revenue from the sales 
# transactions. This will help the company to 
# identify the High sales products which needs to be focused to increase the revenue of the company.

SELECT ProductID, SUM(Price * QuantityPurchased) AS TotalRevenue 
FROM sales_transaction
GROUP BY ProductID 
ORDER BY TotalRevenue DESC LIMIT 10;

# 2. Write a SQL query to find the ten products with the least amount of 
# units sold from the sales transactions, provided that atleast one unit was sold for those products.

SELECT ProductID, SUM(QuantityPurchased) AS TotalUnitsSold 
FROM sales_transaction
GROUP BY ProductID 
HAVING TotalUnitsSold > 0
ORDER BY TotalUnitsSold LIMIT 10;

# 3. Write a SQL query to identify the sales trend to understand the revenue pattern of the company.

SELECT CAST(TransactionDate AS DATE) as DATETRANS, count(*) as Transaction_count, 
SUM(QuantityPurchased) AS TotalUnitsSold, 
SUM(Price * QuantityPurchased) AS TotalSales 
FROM sales_transaction
GROUP BY DATETRANS
ORDER BY DATETRANS DESC;

# 4. Write a SQL query to understand the month on month 
# growth rate of sales of the company which will help understand the growth trend of the company.

WITH monthly_sales AS (
    SELECT
        EXTRACT(MONTH FROM TransactionDate) AS "month",
        SUM(QuantityPurchased * Price) AS total_sales
    FROM
        sales_transaction
    GROUP BY
        EXTRACT(MONTH FROM TransactionDate)
)
SELECT
    "month",
    total_sales,
    LAG(total_sales) OVER (ORDER BY "month") AS previous_month_sales,
    ((total_sales - LAG(total_sales) OVER (ORDER BY "month")) / NULLIF(LAG(total_sales) OVER (ORDER BY "month"), 0)) * 100 AS mom_growth_percentage
FROM
    monthly_sales
ORDER BY
    "month";

# 5. Write a SQL query that describes the number of transaction along with the total amount spent by 
# each customer which are on the higher side and will help us understand the customers 
# who are the high frequency purchase customers in the company.

SELECT CustomerID, COUNT(*) AS NumberOfTransactions,
SUM(Price * QuantityPurchased) AS TotalSpent 
FROM sales_transaction
GROUP BY CustomerID 
HAVING NumberOfTransactions > 10 AND TotalSpent > 1000 
ORDER BY TotalSpent DESC;

# 6. Write a SQL query that describes the number of transaction along with the total amount spent by each customer, 
# which will help us understand the customers who are occasional customers in the company.

SELECT CustomerID, COUNT(*) AS NumberOfTransactions, SUM(Price * QuantityPurchased) AS TotalSpent 
FROM sales_transaction
GROUP BY CustomerID HAVING NumberOfTransactions <= 2 -- Customers with 2 or fewer transactions 
ORDER BY NumberOfTransactions ASC, TotalSpent DESC; 

# 7. Write a SQL query that describes the total number of purchases 
# made by each customer against each productID to understand the repeat customers in the company.

SELECT CustomerID, ProductID, COUNT(*) AS TimesPurchased 
FROM sales_transaction
GROUP BY CustomerID, ProductID HAVING TimesPurchased > 1 
ORDER BY TimesPurchased DESC, CustomerID; 

# 8. Write a SQL query that describes the duration between the first and the last 
# purchase of the customer in that particular company to understand the loyalty of the customer.

WITH transactionDate AS (
    SELECT CustomerID, STR_TO_DATE(TransactionDate_updated, '%Y-%m-%d') AS TransactionDate
    FROM sales_transaction
)
SELECT 
    CustomerID, 
    MIN(TransactionDate) AS FirstPurchase, 
    MAX(TransactionDate) AS LastPurchase, 
    DATEDIFF(MAX(TransactionDate), MIN(TransactionDate)) AS DaysBetweenPurchases
FROM TransactionDate
GROUP BY CustomerID
HAVING DaysBetweenPurchases > 0
ORDER BY DaysBetweenPurchases DESC;

# 9. Write a SQL query that segments customers based on the total quantity 
# of products they have purchased. Also, count the number of customers in each segment. 

CREATE TABLE customer_SEGMENT AS
SELECT t.CustomerID,
  CASE 
    WHEN t.TotalQuantity > 30 THEN "High"
    WHEN t.TotalQuantity BETWEEN 10 AND 30 THEN "Med"
    WHEN t.TotalQuantity BETWEEN 1 AND 10 THEN "Low"
    ELSE "None"
  END AS CustomerSegment
FROM (
  SELECT a.CustomerID, SUM(b.QuantityPurchased) AS TotalQuantity
  FROM customer_profiles a
  JOIN sales_transaction b
  ON a.CustomerID = b.CustomerID
  GROUP BY a.CustomerID
) t;

# Counting distribution of customer segments – 

SELECT CustomerSegment, COUNT(*)
FROM customer_SEGMENT
GROUP BY CustomerSegment;

##################################################