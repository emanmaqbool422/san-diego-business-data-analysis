
# import pandas as pd
# import sqlite3
# import json
# from pathlib import Path

# data_folder = Path("Data")
# database = "san_diego_analysis.db"

# summary = []

# for file in data_folder.glob("*.csv"):

#     df = pd.read_csv(
#         file,
#         usecols=["account_status"],
#         low_memory=False
#     )

#     status_counts = df["account_status"].value_counts().to_dict()

#     summary.append({
#         "file_name": file.name,
#         "total_records": len(df),
#         "status_counts": json.dumps(status_counts)
#     })

# # Connect to local SQLite database
# connection = sqlite3.connect(database)

# # Create summary table
# connection.execute("""
# CREATE TABLE IF NOT EXISTS dataset_summary (
#     file_name TEXT PRIMARY KEY,
#     total_records INTEGER,
#     status_counts TEXT
# )
# """)

# # Save summary records
# connection.executemany("""
# INSERT OR REPLACE INTO dataset_summary
# (file_name, total_records, status_counts)
# VALUES (?, ?, ?)
# """, [
#     (item["file_name"], item["total_records"], item["status_counts"])
#     for item in summary
# ])

# connection.commit()

# # Verify saved records
# saved_data = pd.read_sql_query(
#     "SELECT * FROM dataset_summary",
#     connection
# )

# print("\nDATABASE SUMMARY")
# print(saved_data.to_string(index=False))

# print("\nTOTAL RECORDS:", saved_data["total_records"].sum())

# connection.close()

# print("\nSummary saved successfully!")



# import sqlite3
# import pandas as pd

# connection = sqlite3.connect("san_diego_analysis.db")

# df = pd.read_sql_query(
#     "SELECT * FROM dataset_summary",
#     connection
# )

# active_records = 59390
# pending_records = 56
# inactive_records = 575612

# total_records = active_records + pending_records + inactive_records

# print("TOTAL RECORDS:", total_records)

# print("\nCERTIFICATE STATUS DISTRIBUTION")

# for name, count in [
#     ("Active", active_records),
#     ("Pending", pending_records),
#     ("Cancelled", inactive_records)
# ]:
#     percentage = (count / total_records) * 100
#     print(f"{name}: {count:,} ({percentage:.2f}%)")

# connection.close()

# import pandas as pd
# from pathlib import Path

# data_folder = Path("Data")
# all_keys = []

# for file in data_folder.glob("*.csv"):
#     df = pd.read_csv(
#         file,
#         usecols=["account_key"],
#         low_memory=False
#     )
#     all_keys.extend(df["account_key"].dropna().astype(str))

# keys = pd.Series(all_keys)

# print("Total certificate records:", len(keys))
# print("Unique account keys:", keys.nunique())
# print("Duplicate account-key records:", keys.duplicated().sum())


# import pandas as pd
# from pathlib import Path

# data_folder = Path("Data")
# all_data = []

# for file in data_folder.glob("*.csv"):
#     df = pd.read_csv(
#         file,
#         usecols=["naics_description", "account_status"],
#         low_memory=False
#     )
#     all_data.append(df)

# combined_df = pd.concat(all_data, ignore_index=True)

# industry_counts = (
#     combined_df["naics_description"]
#     .value_counts()
#     .head(15)
# )

# print("TOP 15 INDUSTRIES IN SAN DIEGO")
# print(industry_counts.to_string())

# print("\nTOTAL INDUSTRIES:", combined_df["naics_description"].nunique())



# import pandas as pd
# import sqlite3
# from pathlib import Path

# # 1. Load all six CSV files
# data_folder = Path("Data")
# all_data = []

# for file in data_folder.glob("*.csv"):
#     df = pd.read_csv(
#         file,
#         usecols=["naics_description", "account_status"],
#         low_memory=False
#     )
#     all_data.append(df)

# combined_df = pd.concat(all_data, ignore_index=True)

# # 2. Calculate industry-wise status
# industry_status = pd.crosstab(
#     combined_df["naics_description"],
#     combined_df["account_status"]
# ).reset_index()

# # 3. Add total records
# industry_status["Total_Records"] = (
#     industry_status.drop(columns=["naics_description"])
#     .sum(axis=1)
# )

# # 4. Save results in SQLite
# connection = sqlite3.connect("san_diego_analysis.db")

# industry_status.to_sql(
#     "industry_status",
#     connection,
#     if_exists="replace",
#     index=False
# )

# # 5. Display top 15 industries
# top_15 = industry_status.sort_values(
#     "Total_Records",
#     ascending=False
# ).head(15)

# print("\nTOP 15 INDUSTRIES: ACTIVE VS CANCELLED")
# print(top_15.to_string(index=False))

# print("\nSaved successfully in SQLite database!")

# connection.close()



# import pandas as pd
# import sqlite3

# # 1. Connect to existing database
# connection = sqlite3.connect("san_diego_analysis.db")

# # 2. Load industry status data
# df = pd.read_sql_query(
#     "SELECT * FROM industry_status",
#     connection
# )

# # 3. Calculate resolved certificates
# df["Resolved_Records"] = (
#     df["Active"] + df["Cancelled"]
# )

# # 4. Calculate cancellation rate
# df["Cancellation_Rate"] = (
#     df["Cancelled"] /
#     df["Resolved_Records"] * 100
# )

# # 5. Calculate active rate
# df["Active_Rate"] = (
#     df["Active"] /
#     df["Resolved_Records"] * 100
# )

# # 6. Save results in database
# df.to_sql(
#     "industry_cancellation_analysis",
#     connection,
#     if_exists="replace",
#     index=False
# )

# # 7. Display industries with at least 100 records
# filtered_df = df[df["Resolved_Records"] >= 100]

# top_cancellation = filtered_df.sort_values(
#     "Cancellation_Rate",
#     ascending=False
# ).head(15)

# print("\nTOP 15 INDUSTRIES BY CANCELLATION RATE")
# print(
#     top_cancellation[
#         [
#             "naics_description",
#             "Active",
#             "Cancelled",
#             "Resolved_Records",
#             "Cancellation_Rate"
#         ]
#     ].to_string(index=False)
# )

# print("\nTotal industries analyzed:", len(df))
# print("Results saved in SQLite database.")

# connection.close()



import pandas as pd
import sqlite3

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# Read industry data
df = pd.read_sql_query(
    "SELECT * FROM industry_status",
    connection
)

# Calculate total records
df["Total_Records"] = (
    df["Active"] + df["Cancelled"] + df["Pending"]
)

# Calculate status percentages
df["Cancelled_Share"] = (
    df["Cancelled"] / df["Total_Records"] * 100
)

df["Active_Share"] = (
    df["Active"] / df["Total_Records"] * 100
)

df["Pending_Share"] = (
    df["Pending"] / df["Total_Records"] * 100
)

# Save results
df.to_sql(
    "industry_status_percentages",
    connection,
    if_exists="replace",
    index=False
)

# Filter industries with at least 100 records
filtered_df = df[df["Total_Records"] >= 100]

# Find top 15 by cancelled share
result = filtered_df.sort_values(
    "Cancelled_Share",
    ascending=False
).head(15)

print("\nTOP 15 INDUSTRIES BY CANCELLED CERTIFICATE SHARE")

print(
    result[
        ["naics_description", "Total_Records",
         "Active", "Cancelled", "Cancelled_Share"]
    ].round(2).to_string(index=False)
)

print("\nTotal industries:", len(df))
print("Analysis saved in database successfully!")

connection.close()
