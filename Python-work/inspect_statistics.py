
import sqlite3
import pandas as pd

connection = sqlite3.connect("san_diego_analysis.db")

query = """
SELECT
    naics_description,
    Total_Records,
    Active,
    Cancelled,
    Cancelled_Percentage,
    P_Cancelled_Given_Industry
FROM conditional_probabilities_by_industry
WHERE Total_Records >= 100
ORDER BY Cancelled_Percentage DESC
LIMIT 10
"""

df = pd.read_sql_query(query, connection)

print("\nTOP 10 INDUSTRIES BY CANCELLATION PERCENTAGE")
print(df.to_string(index=False))

print("\nTOP 10 INDUSTRIES BY TOTAL RECORDS")
query2 = """
SELECT naics_description, Total_Records,
       Active, Cancelled, Cancelled_Percentage
FROM conditional_probabilities_by_industry
WHERE Total_Records >= 100
ORDER BY Total_Records DESC
LIMIT 10
"""

df2 = pd.read_sql_query(query2, connection)
print(df2.to_string(index=False))

connection.close()
