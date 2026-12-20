
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# Calculate status frequencies
query = """
SELECT
    account_status,
    COUNT(*) AS frequency
FROM master_business_records
GROUP BY account_status;
"""

df = pd.read_sql_query(query, connection)

# Calculate probabilities
total = df["frequency"].sum()

df["probability"] = df["frequency"] / total
df["percentage"] = df["probability"] * 100

# Display results
print("\nOVERALL EMPIRICAL PROBABILITIES")
print(df.to_string(index=False))

print("\nTotal probability:", df["probability"].sum())

# Save results
df.to_sql(
    "overall_probabilities",
    connection,
    if_exists="replace",
    index=False
)

print("\nResults saved in SQLite database.")

connection.close()
