
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# SQL: Rank industries by total certificate records
query = """
SELECT
    naics_description AS industry,
    COUNT(*) AS total_certificates,
    SUM(CASE WHEN account_status = 'Active' THEN 1 ELSE 0 END) AS active,
    SUM(CASE WHEN account_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled,
    SUM(CASE WHEN account_status = 'Pending' THEN 1 ELSE 0 END) AS pending
FROM master_business_records
WHERE naics_description IS NOT NULL
GROUP BY naics_description
ORDER BY total_certificates DESC
LIMIT 15;
"""

# Execute SQL query
result = pd.read_sql_query(query, connection)

# Save results in database
result.to_sql(
    "top_15_industries",
    connection,
    if_exists="replace",
    index=False
)

print("\nTOP 15 INDUSTRIES IN SAN DIEGO")
print(result.to_string(index=False))

print("\nResults saved in top_15_industries table.")

connection.close()
