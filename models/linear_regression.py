
# ==========================================
# SUPERMARKET SALES ANALYSIS
# LINEAR REGRESSION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np

# ------------------------------------------
# STEP 1: LOAD DATASET
# ------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

data_path = PROJECT_DIR / "dataset" / "cleaned_supermarket_sales.csv"

data = pd.read_csv(data_path)

print("\nDATASET LOADED SUCCESSFULLY!")
print("Dataset shape:", data.shape)

# ------------------------------------------
# STEP 2: FEATURE ENGINEERING
# ------------------------------------------

# Unit price multiplied by quantity
# represents the transaction subtotal before tax.

data["Subtotal"] = data["Unit price"] * data["Quantity"]

# ------------------------------------------
# STEP 3: SELECT FEATURES AND TARGET
# ------------------------------------------

features = [
    "Unit price",
    "Quantity",
    "Subtotal"
]

target = "Total"

X = data[features]
y = data[target]

print("\nINPUT FEATURES:")
print(features)

print("\nTARGET VARIABLE:")
print(target)

# ------------------------------------------
# STEP 4: SPLIT DATASET
# ------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTRAINING RECORDS:", len(X_train))
print("TESTING RECORDS:", len(X_test))

# ------------------------------------------
# STEP 5: CREATE LINEAR REGRESSION MODEL
# ------------------------------------------

model = LinearRegression()

# ------------------------------------------
# STEP 6: TRAIN MODEL
# ------------------------------------------

model.fit(X_train, y_train)

print("\nLINEAR REGRESSION MODEL TRAINED SUCCESSFULLY!")

# ------------------------------------------
# STEP 7: MAKE PREDICTIONS
# ------------------------------------------

y_pred = model.predict(X_test)

# ------------------------------------------
# STEP 8: EVALUATE MODEL
# ------------------------------------------

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION RESULTS")
print("--------------------------------")

print(f"Mean Absolute Error (MAE): {mae:.4f}")

print(f"Mean Squared Error (MSE): {mse:.4f}")

print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")

print(f"R2 Score: {r2:.4f}")

# ------------------------------------------
# STEP 9: MODEL COEFFICIENTS
# ------------------------------------------

print("\nMODEL COEFFICIENTS:")

for feature, coefficient in zip(
    features,
    model.coef_
):
    print(f"{feature}: {coefficient:.4f}")

print("\nINTERCEPT:", round(model.intercept_, 4))

# ------------------------------------------
# STEP 10: ACTUAL VS PREDICTED VALUES
# ------------------------------------------

comparison = pd.DataFrame({
    "Actual Sales": y_test.values,
    "Predicted Sales": y_pred
})

print("\nFIRST 10 ACTUAL VS PREDICTED VALUES:")
print(comparison.head(10).round(2).to_string(index=False))

# ------------------------------------------
# STEP 11: VISUALIZE ACTUAL VS PREDICTED
# ------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    y_test,
    y_pred,
    alpha=0.7
)

minimum = min(y_test.min(), y_pred.min())
maximum = max(y_test.max(), y_pred.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.title("Linear Regression - Actual vs Predicted Sales")
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")

plt.tight_layout()

comparison_path = (
    PROJECT_DIR /
    "models" /
    "linear_regression_actual_vs_predicted.png"
)

plt.savefig(comparison_path, dpi=300)
plt.show()

print("\nACTUAL VS PREDICTED CHART SAVED:")
print(comparison_path)

# ------------------------------------------
# STEP 12: RESIDUAL ANALYSIS
# ------------------------------------------

residuals = y_test - y_pred

plt.figure(figsize=(9, 6))

plt.scatter(
    y_pred,
    residuals,
    alpha=0.7
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.title("Linear Regression - Residual Plot")
plt.xlabel("Predicted Sales")
plt.ylabel("Residuals")

plt.tight_layout()

residual_path = (
    PROJECT_DIR /
    "models" /
    "linear_regression_residuals.png"
)

plt.savefig(residual_path, dpi=300)
plt.show()

print("\nRESIDUAL CHART SAVED:")
print(residual_path)

# ------------------------------------------
# STEP 13: SAVE PREDICTIONS
# ------------------------------------------

comparison_path_csv = (
    PROJECT_DIR /
    "dataset" /
    "linear_regression_predictions.csv"
)

comparison.to_csv(
    comparison_path_csv,
    index=False
)

print("\nPREDICTIONS SAVED:")
print(comparison_path_csv)

print("\nLINEAR REGRESSION COMPLETED!")
