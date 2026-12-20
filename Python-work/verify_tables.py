import sqlite3

conn = sqlite3.connect("san_diego_analysis.db")
cursor = conn.cursor()

print("\nFINAL DATA INTEGRITY CHECK")
print("=" * 45)

# Total records
cursor.execute("SELECT COUNT(*) FROM master_business_records")
print("Total records:", cursor.fetchone()[0])

# Unique account keys
cursor.execute("""
    SELECT COUNT(DISTINCT account_key)
    FROM master_business_records
""")
print("Unique account keys:", cursor.fetchone()[0])

# Duplicate account keys
cursor.execute("""
    SELECT COUNT(*) FROM (
        SELECT account_key
        FROM master_business_records
        GROUP BY account_key
        HAVING COUNT(*) > 1
    )
""")
print("Duplicate account keys:", cursor.fetchone()[0])

# Status distribution
cursor.execute("""
    SELECT account_status, COUNT(*)
    FROM master_business_records
    GROUP BY account_status
    ORDER BY account_status
""")

print("\nSTATUS DISTRIBUTION")
for status, count in cursor.fetchall():
    print(f"{status}: {count:,}")

conn.close()