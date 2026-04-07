# Retail SQL Case Study

This project contains a retail analytics case study built with SQL and three CSV datasets.

## Files

- `sql/retail_case_study.sql` — data cleaning and analysis queries
- `data/raw/customer_profiles.csv`
- `data/raw/product_inventory.csv`
- `data/raw/sales_transactions.csv`

## Dataset Summary

- `customer_profiles.csv`
  - `1000` rows
  - columns: `CustomerID`, `Age`, `Gender`, `Location`, `JoinDate`
  - `13` blank `Location` values

- `product_inventory.csv`
  - `200` rows
  - columns: `ProductID`, `ProductName`, `Category`, `StockLevel`, `Price`

- `sales_transactions.csv`
  - `5002` rows
  - columns: `TransactionID`, `CustomerID`, `ProductID`, `QuantityPurchased`, `TransactionDate`, `Price`
  - `2` duplicate full rows / transaction IDs
  - `20` rows where transaction price does not match the product inventory price

## SQL Workflow Covered

The SQL script includes:

- database selection
- imported-header cleanup
- duplicate removal
- transaction price correction
- null and blank-value cleanup
- transaction date conversion
- product sales summary queries
- customer purchase frequency queries
- category-level performance analysis
- top and bottom product analysis
- daily and monthly sales trend analysis
- high-value and occasional customer analysis
- repeat purchase behavior analysis
- customer loyalty duration analysis
- customer segmentation by total quantity purchased

## How to Use

1. Create a MySQL database.
2. Import the three CSV files into matching tables.
3. Run `sql/retail_case_study.sql`.

## Notes

- The script uses MySQL-style syntax such as `ALTER TABLE`, `STR_TO_DATE`, `DATEDIFF`, and window functions.
- Because the script drops and recreates tables during cleaning, run it in a project-only database rather than a shared environment.
