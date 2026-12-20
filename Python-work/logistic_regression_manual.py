
import sqlite3
import pandas as pd
import numpy as np

from scipy.special import expit
from scipy.optimize import minimize

# Connect to database
connection = sqlite3.connect("san_diego_analysis.db")

# Load data
df = pd.read_sql_query("""
    SELECT account_status, business_start_year
    FROM master_business_records
    WHERE account_status IN ('Active', 'Cancelled')
      AND business_start_year BETWEEN 1800 AND 2026
""", connection)

# Clean year values
df["business_start_year"] = pd.to_numeric(
    df["business_start_year"], errors="coerce"
)
df = df.dropna(subset=["business_start_year"])

# Prepare target
y = (df["account_status"] == "Active").astype(int).to_numpy()
years = df["business_start_year"].to_numpy(dtype=float)

# Stratified 80/20 train-test split
rng = np.random.default_rng(42)

active_indices = np.where(y == 1)[0]
cancelled_indices = np.where(y == 0)[0]

train_indices = np.concatenate([
    rng.permutation(active_indices)[:int(len(active_indices) * 0.8)],
    rng.permutation(cancelled_indices)[:int(len(cancelled_indices) * 0.8)]
])

test_indices = np.setdiff1d(
    np.arange(len(y)), train_indices
)

# Standardize using training data only
year_mean = years[train_indices].mean()
year_std = years[train_indices].std()

X_train_year = (years[train_indices] - year_mean) / year_std
X_test_year = (years[test_indices] - year_mean) / year_std

X_train = np.column_stack([
    np.ones(len(X_train_year)), X_train_year
])

X_test = np.column_stack([
    np.ones(len(X_test_year)), X_test_year
])

y_train = y[train_indices]
y_test = y[test_indices]

# Regularized Negative Log-Likelihood and Gradient
def loss_and_gradient(beta):
    z = X_train @ beta

    loss_value = np.mean(
        np.logaddexp(0, z) - y_train * z
    )

    regularization = 0.01
    loss_value += (
        regularization / 2
    ) * np.sum(beta[1:] ** 2)

    probabilities = expit(z)

    gradient = (
        X_train.T @ (probabilities - y_train)
    ) / len(y_train)

    gradient[1:] += regularization * beta[1:]

    return loss_value, gradient

# Train Logistic Regression using Maximum Likelihood
result = minimize(
    fun=lambda beta: loss_and_gradient(beta)[0],
    x0=np.zeros(2),
    jac=lambda beta: loss_and_gradient(beta)[1],
    method="L-BFGS-B",
    options={
        "maxiter": 5000,
        "ftol": 1e-9,
        "gtol": 1e-6,
        "maxls": 50
    }
)


# Select threshold using training data
train_probabilities = expit(X_train @ result.x)

best_threshold = 0.5
best_balanced_accuracy = 0

for threshold in np.linspace(0.01, 0.50, 100):
    train_predictions = (
        train_probabilities >= threshold
    ).astype(int)

    tp = np.sum((train_predictions == 1) & (y_train == 1))
    tn = np.sum((train_predictions == 0) & (y_train == 0))
    fp = np.sum((train_predictions == 1) & (y_train == 0))
    fn = np.sum((train_predictions == 0) & (y_train == 1))

    sensitivity = tp / max(tp + fn, 1)
    specificity = tn / max(tn + fp, 1)

    score = (sensitivity + specificity) / 2

    if score > best_balanced_accuracy:
        best_balanced_accuracy = score
        best_threshold = threshold

# Evaluate on unseen test data
probabilities = expit(X_test @ result.x)

predictions = (
    probabilities >= best_threshold
).astype(int)

print("Selected threshold:", round(best_threshold, 4))
print("Training balanced accuracy:", round(best_balanced_accuracy, 4))


accuracy = np.mean(predictions == y_test)

true_positive = np.sum((predictions == 1) & (y_test == 1))
true_negative = np.sum((predictions == 0) & (y_test == 0))
false_positive = np.sum((predictions == 1) & (y_test == 0))
false_negative = np.sum((predictions == 0) & (y_test == 1))

precision = true_positive / max(true_positive + false_positive, 1)
recall = true_positive / max(true_positive + false_negative, 1)

f1_score = (
    2 * precision * recall / (precision + recall)
    if precision + recall > 0 else 0
)

balanced_accuracy = (
    recall + true_negative / max(true_negative + false_positive, 1)
) / 2

# Display results
print("\nLOGISTIC REGRESSION RESULTS")
print("---------------------------")
print("Model converged:", result.success)
print("Optimizer message:", result.message)
print("Intercept:", result.x[0])
print("Year coefficient:", result.x[1])
print("Accuracy:", round(accuracy, 4))
print("Balanced Accuracy:", round(balanced_accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1_score, 4))
print("Training records:", len(train_indices))
print("Testing records:", len(test_indices))

# Save results in SQLite
results = pd.DataFrame({
    "metric": [
        "Model converged",
        "Intercept",
        "Year coefficient",
        "Accuracy",
        "Balanced Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "Training records",
        "Testing records"
    ],
    "value": [
        str(result.success),
        result.x[0],
        result.x[1],
        accuracy,
        balanced_accuracy,
        precision,
        recall,
        f1_score,
        len(train_indices),
        len(test_indices)
    ]
})

results.to_sql(
    "logistic_regression_results",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("\nResults saved in SQLite database.")
