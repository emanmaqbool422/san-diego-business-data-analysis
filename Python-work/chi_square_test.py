import sqlite3
import pandas as pd
from scipy.stats import chi2_contingency

connection = sqlite3.connect("san_diego_analysis.db")

query = """
SELECT
    naics_description,
    Active,
    Cancelled,
    Pending
FROM industry_status;
"""

df = pd.read_sql_query(query, connection)

# Remove industries with no records in any status
df = df[(df[["Active", "Cancelled", "Pending"]].sum(axis=1)) > 0]

contingency_table = df[["Active", "Cancelled", "Pending"]]

chi2, p_value, dof, expected = chi2_contingency(contingency_table)

print("\nCHI-SQUARE TEST OF INDEPENDENCE")
print("--------------------------------")
print("Chi-square statistic:", chi2)
print("Degrees of freedom:", dof)
print("P-value:", p_value)

if p_value < 0.05:
    print("\nResult: Significant association exists between industry and certificate status.")
else:
    print("\nResult: No statistically significant association was detected.")

print("\nExpected frequencies calculated:", expected.shape)

results = pd.DataFrame({
    "chi_square": [chi2],
    "degrees_of_freedom": [dof],
    "p_value": [p_value],
    "significance_level": [0.05]
})

results.to_sql(
    "chi_square_results",
    connection,
    if_exists="replace",
    index=False
)

print("\nResults saved in SQLite database.")

connection.close()