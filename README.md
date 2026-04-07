# PhonePe and Retail Analytics Case Studies

This repository contains two independent data analytics projects organized for public sharing:

1. `phonepe-pulse-analysis` — Python-based analysis of the PhonePe Pulse Excel dataset
2. `retail-sql-case-study` — SQL-based retail data cleaning and exploratory analysis using CSV datasets

## Suggested Public Repository Name

Recommended name:

- `phonepe-retail-analytics-case-studies`

Other good options:

- `data-analytics-case-studies`
- `sql-and-python-analytics-case-studies`

## Repository Structure

```text
.
├── README.md
├── .gitignore
├── phonepe-pulse-analysis/
│   ├── README.md
│   ├── requirements.txt
│   ├── data/
│   │   └── raw/
│   │       └── phonepe_pulse_raw_data_q12018_to_q22021.xlsx
│   └── src/
│       └── phonepe_analysis.py
└── retail-sql-case-study/
    ├── README.md
    ├── data/
    │   └── raw/
    │       ├── customer_profiles.csv
    │       ├── product_inventory.csv
    │       └── sales_transactions.csv
    └── sql/
        └── retail_case_study.sql
```

## Project Overview

### 1. PhonePe Pulse Analysis

This project uses Python and `pandas` to analyze transaction, user, device, district, and demographic data from the PhonePe Pulse workbook.

Main tasks covered by the script:

- dataset preview and profiling
- descriptive statistics and data types
- missing value checks
- state-level transaction and amount summaries
- top and bottom states by transaction volume
- most frequent transaction types by state and quarter
- top device brands by state
- district population rankings
- app usage trends
- district code mapping export
- registered-user-to-population ratio analysis
- correlation between population and transaction volume
- average transaction amount per user

The script has been updated to use relative project paths so it is safe to publish and run on different machines.

### 2. Retail SQL Case Study

This project uses SQL and three CSV datasets to perform data cleaning, quality checks, exploratory analysis, and customer segmentation.

Main tasks covered by the SQL:

- imported-column cleanup for BOM-affected headers
- duplicate transaction detection and removal
- correction of mismatched transaction prices
- null and blank location cleanup
- transaction date casting
- sales summaries by product and category
- customer purchase frequency analysis
- sales trend and month-on-month growth analysis
- high-frequency and occasional customer analysis
- repeat purchase and loyalty analysis
- customer segmentation by total quantity purchased

## Data Quality Notes

### Retail CSV datasets

- `customer_profiles.csv`: `1000` rows, `13` blank `Location` values
- `product_inventory.csv`: `200` rows, no duplicate `ProductID`
- `sales_transactions.csv`: `5002` rows, `2` duplicate full rows / transaction IDs, `20` sales price mismatches versus inventory price

### PhonePe workbook

Workbook sheets include:

- `State_Txn and Users`
- `State_TxnSplit`
- `State_DeviceData`
- `District_Txn and Users`
- `District Demographics`
- `Admin`

## How to Run

### PhonePe project

```bash
pip install -r phonepe-pulse-analysis/requirements.txt
python phonepe-pulse-analysis/src/phonepe_analysis.py
```

The script writes generated files to `phonepe-pulse-analysis/outputs/`.

### Retail SQL project

1. Create a MySQL database.
2. Import the CSV files from `retail-sql-case-study/data/raw/`.
3. Run `retail-sql-case-study/sql/retail_case_study.sql`.

## Notes

- The SQL project assumes MySQL-style syntax.
- The SQL script contains table creation and drop operations, so it should be run in a disposable or project-specific database.
- The PhonePe script depends on `pandas` and `openpyxl`.

