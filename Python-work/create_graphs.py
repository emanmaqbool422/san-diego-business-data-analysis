
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Connect to SQLite database
connection = sqlite3.connect("san_diego_analysis.db")

# 2. Read saved industry data
df = pd.read_sql_query(
    "SELECT * FROM industry_status",
    connection
)

connection.close()

# 3. Select top 15 industries
top_15 = df.sort_values(
    "Total_Records",
    ascending=False
).head(15).sort_values("Total_Records")

# 4. Create bar graph
plt.figure(figsize=(13, 9))

top_15.plot(
    x="naics_description",
    y=["Active", "Cancelled"],
    kind="barh",
    figsize=(13, 9),
    width=0.8
)

plt.title(
    "Top 15 Industries: Active vs Cancelled Certificates",
    fontsize=15
)

plt.xlabel("Number of Certificate Records")
plt.ylabel("Industry")
plt.legend(title="Certificate Status")
plt.tight_layout()

# 5. Save graph
Path("Graphs").mkdir(exist_ok=True)

plt.savefig(
    "Graphs/industry_status_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

print("Graph saved successfully!")
print("Location: Graphs/industry_status_comparison.png")

plt.show()



# 6. Calculate overall certificate status

data_folder = Path("Data")
all_statuses = []

for file in data_folder.glob("*.csv"):
    data = pd.read_csv(
        file,
        usecols=["account_status"],
        low_memory=False
    )
    all_statuses.extend(data["account_status"].dropna())

status_counts = pd.Series(all_statuses).value_counts()

status_summary = pd.DataFrame({
    "Status": status_counts.index,
    "Total_Records": status_counts.values
})

status_summary["Percentage"] = (
    status_summary["Total_Records"] /
    status_summary["Total_Records"].sum() * 100
)

# 7. Save results in SQLite
connection = sqlite3.connect("san_diego_analysis.db")

status_summary.to_sql(
    "status_distribution",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

# 8. Create pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    status_summary["Total_Records"],
    labels=status_summary["Status"],
    autopct="%1.2f%%",
    startangle=90
)

plt.title("Overall Business Certificate Status Distribution")
plt.tight_layout()

plt.savefig(
    "Graphs/certificate_status_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nStatus Distribution:")
print(status_summary.to_string(index=False))
print("\nPie chart saved successfully!")

plt.show()
