
import sqlite3
import pandas as pd

connection = sqlite3.connect("san_diego_analysis.db")

query = """
WITH industry_ranking AS (
    SELECT
        business_start_year,
        naics_description AS industry,
        COUNT(*) AS total_records,
        ROW_NUMBER() OVER (
            PARTITION BY business_start_year
            ORDER BY COUNT(*) DESC
        ) AS industry_rank
    FROM master_business_records
    WHERE business_start_year IS NOT NULL
      AND naics_description IS NOT NULL
    GROUP BY business_start_year, naics_description
)
SELECT
    business_start_year,
    industry,
    total_records,
    industry_rank
FROM industry_ranking
WHERE industry_rank <= 5
ORDER BY business_start_year, industry_rank;
"""

result = pd.read_sql_query(query, connection)

result.to_sql(
    "yearly_top_5_industries",
    connection,
    if_exists="replace",
    index=False
)

print("\nTOP 5 INDUSTRIES BY YEAR")
print(result.tail(30).to_string(index=False))

print("\nTotal results:", len(result))
print("Saved in SQLite successfully!")

connection.close()
