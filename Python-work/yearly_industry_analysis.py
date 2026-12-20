
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# SQL: Industry records by business start year
query = """
SELECT
    business_start_year,
    naics_description AS industry,
    COUNT(*) AS total_certificates,
    SUM(CASE WHEN account_status = 'Active' THEN 1 ELSE 0 END) AS active,
    SUM(CASE WHEN account_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled,
    SUM(CASE WHEN account_status = 'Pending' THEN 1 ELSE 0 END) AS pending
FROM master_business_records
WHERE business_start_year IS NOT NULL
  AND naics_description IS NOT NULL
GROUP BY business_start_year, naics_description
ORDER BY business_start_year, total_certificates DESC;
"""

# Execute query
result = pd.read_sql_query(query, connection)

# Save results in SQLite
result.to_sql(
    "yearly_industry_analysis",
    connection,
    if_exists="replace",
    index=False
)

# Display latest 20 records
print("\nYEAR-WISE INDUSTRY ANALYSIS")
print(result.tail(20).to_string(index=False))

print("\nTotal rows:", len(result))
print("Results saved in SQLite database.")

connection.close()
