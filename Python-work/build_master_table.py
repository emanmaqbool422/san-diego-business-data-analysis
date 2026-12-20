
import pandas as pd
import sqlite3
from pathlib import Path

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

data_folder = Path("Data")
all_data = []

# Read required columns from all CSV files
columns = [
    "account_key",
    "account_status",
    "date_business_start",
    "date_account_creation",
    "naics_description"
]

for file in data_folder.glob("*.csv"):

    df = pd.read_csv(
        file,
        usecols=columns,
        low_memory=False
    )

    all_data.append(df)

# Combine all records
master_df = pd.concat(
    all_data,
    ignore_index=True
)

# Convert dates
master_df["date_business_start"] = pd.to_datetime(
    master_df["date_business_start"],
    errors="coerce"
)

master_df["date_account_creation"] = pd.to_datetime(
    master_df["date_account_creation"],
    errors="coerce"
)

# Extract business start year
master_df["business_start_year"] = (
    master_df["date_business_start"].dt.year
)

# Save master table
master_df.to_sql(
    "master_business_records",
    connection,
    if_exists="replace",
    index=False
)

# Verify saved data
result = pd.read_sql_query("""
SELECT COUNT(*) AS total_records,
       COUNT(DISTINCT account_key) AS unique_accounts
FROM master_business_records
""", connection)

print(result.to_string(index=False))

print("\nMaster table created successfully!")

connection.close()
