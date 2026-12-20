import sqlite3
import pandas as pd

connection = sqlite3.connect("san_diego_analysis.db")

query = """
SELECT
    naics_description,
    Total_Records,
    Active,
    Cancelled,
    Pending
FROM industry_status;
"""

df = pd.read_sql_query(query, connection)

df["P_Cancelled_Given_Industry"] = (
    df["Cancelled"] / df["Total_Records"]
)

df["P_Active_Given_Industry"] = (
    df["Active"] / df["Total_Records"]
)

df["P_Pending_Given_Industry"] = (
    df["Pending"] / df["Total_Records"]
)

df["Cancelled_Percentage"] = (
    df["P_Cancelled_Given_Industry"] * 100
)

df = df.sort_values(
    "P_Cancelled_Given_Industry",
    ascending=False
)

print("\nCONDITIONAL PROBABILITY BY INDUSTRY")
print(df.head(15).to_string(index=False))

df.to_sql(
    "conditional_probabilities_by_industry",
    connection,
    if_exists="replace",
    index=False
)

print("\nResults saved in SQLite database.")

connection.close()