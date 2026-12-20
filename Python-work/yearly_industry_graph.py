
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# Get top 5 industries overall
top_industries = pd.read_sql_query("""
    SELECT industry
    FROM top_15_industries
    ORDER BY total_certificates DESC
    LIMIT 5
""", connection)

# Get yearly records for valid years only
query = """
SELECT
    business_start_year,
    naics_description AS industry,
    COUNT(*) AS total_records
FROM master_business_records
WHERE business_start_year BETWEEN 1800 AND 2026
  AND naics_description IN (
      SELECT industry
      FROM top_15_industries
      ORDER BY total_certificates DESC
      LIMIT 5
  )
GROUP BY business_start_year, naics_description
ORDER BY business_start_year;
"""

df = pd.read_sql_query(query, connection)

# Save filtered graph data in SQLite
df.to_sql(
    "top_5_industry_yearly_trends",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

# Create line graph
pivot_df = df.pivot(
    index="business_start_year",
    columns="industry",
    values="total_records"
).fillna(0)

plt.figure(figsize=(14, 7))

for industry in pivot_df.columns:
    plt.plot(
        pivot_df.index,
        pivot_df[industry],
        marker="o",
        label=industry
    )

plt.title("Historical Business Certificate Records: Top 5 Industries")
plt.xlabel("Business Start Year")
plt.ylabel("Number of Certificate Records")
plt.legend(fontsize=8)
plt.grid(True, alpha=0.3)
plt.tight_layout()

Path("Graphs").mkdir(exist_ok=True)

plt.savefig(
    "Graphs/yearly_industry_trends.png",
    dpi=300,
    bbox_inches="tight"
)

print("Valid year range: 1800–2026")
print("Years included:", df["business_start_year"].nunique())
print("Graph data rows:", len(df))
print("Graph data saved in SQLite.")
print("Graph saved: Graphs/yearly_industry_trends.png")

plt.show()
