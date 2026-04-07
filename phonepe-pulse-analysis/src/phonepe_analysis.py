from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "phonepe_pulse_raw_data_q12018_to_q22021.xlsx"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

sheets = pd.read_excel(DATA_PATH, sheet_name=None)

df_State_Txn_Users       = sheets["State_Txn and Users"]
df_State_TxnSplit        = sheets["State_TxnSplit"]
df_State_DeviceData      = sheets["State_DeviceData"]
df_District_Txn_Users    = sheets["District_Txn and Users"]
df_District_Demographics = sheets["District Demographics"]

# for first five rows in state_txn and users

df_State_Txn_Users.head() 

# for bottom 10 rows 

df_State_TxnSplit.tail()

# for first 10 rows

df_State_DeviceData.head(10)

# for middle 10 rows 

mid = len(df_State_DeviceData) // 2  # to find middle index 

df_State_DeviceData.iloc[mid-5 : mid+5]

# for display last and first 10 rows 

df_District_Txn_Users.head(10)
df_District_Txn_Users.tail(10)

# display every 10th row

df_District_Demographics.iloc[::10]

## Display basic statistics 

# describe() gives mean, median, std, min, max etc automatically
df_State_Txn_Users.describe()
df_State_TxnSplit.describe()
df_State_DeviceData.describe()
df_District_Txn_Users.describe()
df_District_Demographics.describe()

## Display data type of each dataset and each column

# State Txn and Users
print("State Txn and Users")
print(df_State_Txn_Users.dtypes)

# State TxnSplit
print("\nState TxnSplit")
print(df_State_TxnSplit.dtypes)

# State DeviceData
print("\nState DeviceData")
print(df_State_DeviceData.dtypes)

# District Txn and Users
print("\nDistrict Txn and Users")
print(df_District_Txn_Users.dtypes)

# District Demographics
print("\nDistrict Demographics")
print(df_District_Demographics.dtypes) 
 

## Check missing values in each dataset


print("State Txn and Users:")
print(df_State_Txn_Users.isnull().sum())

print("\nState TxnSplit:")
print(df_State_TxnSplit.isnull().sum())

print("\nState DeviceData:")
print(df_State_DeviceData.isnull().sum())

print("\nDistrict Txn and Users:")
print(df_District_Txn_Users.isnull().sum())

print("\nDistrict Demographics:")
print(df_District_Demographics.isnull().sum()) 


## Percentage of missing vales for each column that has missing value 


print("State Txn and Users:")
print(df_State_Txn_Users.isnull().sum() / len(df_State_Txn_Users) * 100)

print("\nDistrict Txn and Users:")
print(df_District_Txn_Users.isnull().sum() / len(df_District_Txn_Users) * 100) 

# Column with highest missing values percentage

print("State Txn and Users:")
missing = df_State_Txn_Users.isnull().sum() / len(df_State_Txn_Users) * 100
print(missing[missing == missing.max()]) # amount has the highest = 0.19%


print("\nDistrict Txn and Users:")
missing = df_District_Txn_Users.isnull().sum() / len(df_District_Txn_Users) * 100
print(missing[missing == missing.max()]) # code has the highest = 0.27%


## Create a summary

# Calculate total number of states and districts 

# Total number of States
print("Total number of States:")
print(df_State_Txn_Users["State"].nunique()) #Total states = 36

# Total number of Districts
print("\nTotal number of Districts:")
print(df_District_Txn_Users["District"].nunique()) # Total districts = 723

# State with highest number of districts
print(df_District_Txn_Users.groupby("State")["District"].nunique().idxmax()) # Uttar pradesh


## Calculate the total number of transactions and total transaction amount for each state 


# Total transactions and amount per state over the years
result = df_State_Txn_Users.groupby("State").agg(
    Total_Transactions = ("Transactions", "sum"),
    Total_Amount       = ("Amount (INR)", "sum")
).reset_index()

print(result.to_string(index=False))


# total transactions per state
state_transactions = df_State_Txn_Users.groupby("State")["Transactions"].sum().reset_index()
state_transactions.columns = ["State", "Total_Transactions"]

# Top 5 states with HIGHEST transactions
top5_high = state_transactions.sort_values("Total_Transactions", ascending=False).head()

# Top 5 states with LOWEST transactions
top5_low = state_transactions.sort_values("Total_Transactions", ascending=True).head()

# results
print("Top 5 States with HIGHEST Transaction Volume:")
print(top5_high.to_string(index=False))

print("\nTop 5 States with LOWEST Transaction Volume:")
print(top5_low.to_string(index=False)) 


# For each state and quarter the most frequent transaction type

# Define function
def most_frequent(x):
    return x.value_counts().idxmax()

# Most frequent transaction type for each state and quarter
result = df_State_TxnSplit.groupby(
    ["State", "Quarter"])["Transaction Type"].agg(most_frequent
).reset_index()

result.columns = ["State", "Quarter", "Most Frequent Transaction Type"]

print(result.to_string(index=False)) 


## Device Brand that has highest number of registered users in each state 

# Define function
def most_users(x):
    return x.value_counts().idxmax()

# Device brand with highest users in each state
result = df_State_DeviceData.groupby(
    "State")["Brand"].agg(most_users
).reset_index()

result.columns = ["State", "Top Device Brand"]

print(result.to_string(index=False)) 
 

## Top districts with highest population
result = df_District_Demographics.groupby(
    ["State", "District"])["Population"].sum().reset_index()

# Sort by highest population
result = result.sort_values("Population", ascending=False).reset_index(drop=True)

# Add rank column
result.index = result.index + 1
result.index.name = "Rank"

print(result.to_string()) 


## Average transaction value for each state
result = df_State_Txn_Users.groupby("State")["Amount (INR)"].mean().reset_index()

result.columns = ["State", "Average Transaction Value (INR)"]

# Sort by highest average
result = result.sort_values(
    "Average Transaction Value (INR)", ascending=False).reset_index(drop=True)

# Add rank
result.index = result.index + 1
result.index.name = "Rank"

print(result.to_string()) 


# average transaction value per state
result = df_State_Txn_Users.groupby("State")["Amount (INR)"].mean().reset_index()
result.columns = ["State", "Average Transaction Value (INR)"]
result["Average Transaction Value (INR)"] = result[
    "Average Transaction Value (INR)"].round(2)

# Top 5 states with HIGHEST average transaction value
top5_high = result.sort_values(
    "Average Transaction Value (INR)", ascending=False).head()

# Top 5 states with LOWEST average transaction value
top5_low = result.sort_values(
    "Average Transaction Value (INR)", ascending=True).head()

# results
print("Top 5 States with HIGHEST Average Transaction Value:")
print(top5_high.to_string(index=False))

print("\nTop 5 States with LOWEST Average Transaction Value:")
print(top5_low.to_string(index=False)) 


## App usage trends 

# Total app opens per state over years and quarters
result = df_State_Txn_Users.groupby(
    ["State", "Year", "Quarter"])["App Opens"].sum().reset_index()

result.columns = ["State", "Year", "Quarter", "Total App Opens"]

# Sort by highest app opens
result = result.sort_values(
    "Total App Opens", ascending=False).reset_index(drop=True)

# Add rank
result.index = result.index + 1
result.index.name = "Rank"

print(result.to_string()) 


## Unique mapping between district name and district code 

result = df_District_Demographics[
    ["Code", "District"]].drop_duplicates().reset_index(drop=True)

# Sort by code
result = result.sort_values("Code").reset_index(drop=True)

result.index = result.index + 1
result.index.name = "Sr No"

print(result.to_string()) 

# Save to project output folder
mapping_output_path = OUTPUT_DIR / "district_code_mapping.csv"
result.to_csv(mapping_output_path, index=True)

print("CSV file created successfully!")
print(f"Total unique districts: {len(result)}")
print(f"CSV file exported successfully: {mapping_output_path}")


## Data quality check(ensure data consistency across state and district levels) 

# For each state calculate totals from DISTRICT level data 

result = df_District_Txn_Users.groupby("State").agg(
    Total_Transactions     = ("Transactions",     "sum"),
    Total_Amount_INR       = ("Amount (INR)",     "sum"),
    Total_Registered_Users = ("Registered Users", "sum")
).reset_index()

# Sort by state name
result = result.sort_values("State").reset_index(drop=True)

result.index = result.index + 1
result.index.name = "Sr No"

print("Total Transactions, Amount and Registered Users by State (District Level):")
print(result.to_string())

## Data merging 

# Calculate total registered users per state
state_users = df_State_Txn_Users.groupby("State").agg(
    Total_Registered_Users = ("Registered Users", "sum")
).reset_index()

# Calculate total population per state from demographics
state_population = df_District_Demographics.groupby("State").agg(
    Total_Population = ("Population", "sum")
).reset_index()

# Merge both datasets
merged = state_users.merge(state_population, on="State")

# Calculate ratio
merged["Registered_Users_to_Population_Ratio"] = (
    merged["Total_Registered_Users"] / merged["Total_Population"]
).round(4)

# Sort by highest ratio
merged = merged.sort_values(
    "Registered_Users_to_Population_Ratio", ascending=False).reset_index(drop=True)

merged.index = merged.index + 1
merged.index.name = "Rank"

print("Ratio of Registered Users to Population for each State:")
print(merged.to_string()) 

## Correlate between population density and transaction volume

# Transactions per district
district_txn = df_District_Txn_Users.groupby(
    ["State", "District"])["Transactions"].sum().reset_index()

# Population per district
district_pop = df_District_Demographics.groupby(
    ["State", "District"])["Population"].sum().reset_index()

# Merge both
merged = district_txn.merge(district_pop, on=["State", "District"])

# Calculate correlation
correlation = merged["Transactions"].corr(merged["Population"])
print(f"Correlation : {correlation:.4f}")  # weak correlation = 0.4 


## Average transaction amount per user 

# Step 1 - Get total transaction amount per state
state_amount = df_State_Txn_Users.groupby("State").agg(
    Total_Amount = ("Amount (INR)", "sum"),
    Total_Users  = ("Registered Users", "sum")
).reset_index()

# Step 2 - Calculate average transaction amount per user
state_amount["Avg_Transaction_Per_User"] = (
    state_amount["Total_Amount"] / state_amount["Total_Users"]
).round(2)

# Step 3 - Sort by highest average
state_amount = state_amount.sort_values(
    "Avg_Transaction_Per_User", ascending=False).reset_index(drop=True)

state_amount.index = state_amount.index + 1
state_amount.index.name = "Rank" 

# Step 4 - Result
print("Average Transaction Amount per User for each State:")
print(state_amount.to_string()) 



# Top 5 HIGHEST average transaction amount per user
top5_high = state_amount.sort_values(
    "Avg_Transaction_Per_User", ascending=False).head().reset_index(drop=True)
top5_high.index = top5_high.index + 1
top5_high.index.name = "Rank"

# Top 5 LOWEST average transaction amount per user
top5_low = state_amount.sort_values(
    "Avg_Transaction_Per_User", ascending=True).head().reset_index(drop=True)
top5_low.index = top5_low.index + 1
top5_low.index.name = "Rank"

# Results
print("Top 5 States with HIGHEST Average Transaction Amount per User:")
print(top5_high[["State", "Avg_Transaction_Per_User"]].to_string())

print("\nTop 5 States with LOWEST Average Transaction Amount per User:")
print(top5_low[["State", "Avg_Transaction_Per_User"]].to_string()) 







