import sqlite3

conn = sqlite3.connect("san_diego_analysis.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT
        account_key,
        date_business_start,
        business_start_year
    FROM master_business_records
    WHERE business_start_year < 1800
       OR business_start_year > 2026
    ORDER BY business_start_year
    LIMIT 40;
""")

print("\nOUTLIER DATE RECORDS")
print("=" * 65)

for row in cursor.fetchall():
    print(row)

conn.close()