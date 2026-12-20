import sqlite3
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

connection = sqlite3.connect("san_diego_analysis.db")

df = pd.read_sql_query("""
    SELECT account_status, naics_description, business_start_year
    FROM master_business_records
    WHERE account_status IN ('Active', 'Cancelled')
""", connection)

# Prepare features and target
X = df[["naics_description", "business_start_year"]]
y = (df["account_status"] == "Active").astype(int)

# Prepare categorical and numerical features
preprocessor = ColumnTransformer([
    ("industry", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), ["naics_description"]),

    ("year", Pipeline([
        ("imputer", SimpleImputer(strategy="median"))
    ]), ["business_start_year"])
])

# Build model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train and evaluate
model.fit(X_train, y_train)
predictions = model.predict(X_test)

metrics = {
    "Accuracy": accuracy_score(y_test, predictions),
    "Balanced Accuracy": balanced_accuracy_score(y_test, predictions),
    "Precision": precision_score(y_test, predictions, zero_division=0),
    "Recall": recall_score(y_test, predictions, zero_division=0),
    "F1 Score": f1_score(y_test, predictions, zero_division=0)
}

print("\nLOGISTIC REGRESSION RESULTS")
print("---------------------------")

for name, value in metrics.items():
    print(f"{name}: {value:.4f}")

results = pd.DataFrame({
    "metric": list(metrics.keys()),
    "value": list(metrics.values())
})

results.to_sql(
    "logistic_regression_results",
    connection,
    if_exists="replace",
    index=False
)

print("\nResults saved in SQLite database.")

connection.close()