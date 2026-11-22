
# ==========================================
# SUPERMARKET SALES ANALYSIS
# IMPROVED RANDOM FOREST EXPERIMENT
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# ------------------------------------------
# STEP 1: LOAD DATA
# ------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

data_path = PROJECT_DIR / "dataset" / "cleaned_supermarket_sales.csv"

data = pd.read_csv(data_path)

print("\nDATASET LOADED SUCCESSFULLY!")
print("Dataset shape:", data.shape)

# ------------------------------------------
# STEP 2: FEATURE ENGINEERING
# ------------------------------------------

data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
data["Time"] = pd.to_datetime(
    data["Time"],
    format="%H:%M",
    errors="coerce"
)

data["Month"] = data["Date"].dt.month
data["Day"] = data["Date"].dt.day
data["Hour"] = data["Time"].dt.hour

# ------------------------------------------
# STEP 3: SELECT FEATURES
# ------------------------------------------

features = [
    "Unit price",
    "Quantity",
    "Tax 5%",
    "Total",
    "cogs",
    "gross income",
    "Rating",
    "Branch",
    "City",
    "Gender",
    "Customer type",
    "Payment",
    "Month",
    "Day",
    "Hour"
]

target = "Product line"

X = data[features].copy()
y = data[target].copy()

print("\nTOTAL INPUT FEATURES:", len(features))
print("TARGET CLASSES:", y.nunique())

# ------------------------------------------
# STEP 4: IDENTIFY FEATURE TYPES
# ------------------------------------------

numerical_features = [
    "Unit price",
    "Quantity",
    "Tax 5%",
    "Total",
    "cogs",
    "gross income",
    "Rating",
    "Month",
    "Day",
    "Hour"
]

categorical_features = [
    "Branch",
    "City",
    "Gender",
    "Customer type",
    "Payment"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# ------------------------------------------
# STEP 5: TRAIN-TEST SPLIT
# ------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTRAINING RECORDS:", len(X_train))
print("TESTING RECORDS:", len(X_test))

# ------------------------------------------
# STEP 6: CREATE MODEL
# ------------------------------------------

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                max_features="sqrt",
                min_samples_leaf=2,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1
            )
        )
    ]
)

# ------------------------------------------
# STEP 7: TRAIN MODEL
# ------------------------------------------

model.fit(X_train, y_train)

print("\nIMPROVED RANDOM FOREST TRAINED!")

# ------------------------------------------
# STEP 8: PREDICTIONS
# ------------------------------------------

y_pred = model.predict(X_test)

# ------------------------------------------
# STEP 9: ACCURACY
# ------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nIMPROVED MODEL ACCURACY:")
print(f"{accuracy * 100:.2f}%")

print("\nCLASSIFICATION REPORT:")

print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)

# ------------------------------------------
# STEP 10: CONFUSION MATRIX
# ------------------------------------------

labels = model.named_steps["classifier"].classes_

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print("\nCONFUSION MATRIX:")
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

fig, ax = plt.subplots(figsize=(10, 8))

display.plot(
    ax=ax,
    cmap="Blues",
    xticks_rotation=45,
    colorbar=False
)

plt.title("Improved Random Forest Classification")
plt.tight_layout()

chart_path = (
    PROJECT_DIR /
    "models" /
    "random_forest_improved_confusion_matrix.png"
)

plt.savefig(chart_path, dpi=300)
plt.show()

print("\nCONFUSION MATRIX SAVED:", chart_path)

# ------------------------------------------
# STEP 11: FEATURE IMPORTANCE
# ------------------------------------------

classifier = model.named_steps["classifier"]

feature_names = model.named_steps[
    "preprocessor"
].get_feature_names_out()

importance = pd.DataFrame({
    "Feature": feature_names,
    "Importance": classifier.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTOP 15 IMPORTANT FEATURES:")
print(importance.head(15).to_string(index=False))

# ------------------------------------------
# STEP 12: FEATURE IMPORTANCE CHART
# ------------------------------------------

top_features = importance.head(15).sort_values(
    by="Importance"
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.title("Improved Random Forest Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Features")

plt.tight_layout()

importance_path = (
    PROJECT_DIR /
    "models" /
    "random_forest_improved_feature_importance.png"
)

plt.savefig(importance_path, dpi=300)
plt.show()

print("\nFEATURE IMPORTANCE SAVED:", importance_path)

# ------------------------------------------
# STEP 13: SAVE RESULTS
# ------------------------------------------

results = pd.DataFrame({
    "Actual Product Line": y_test.values,
    "Predicted Product Line": y_pred
})

results_path = (
    PROJECT_DIR /
    "dataset" /
    "random_forest_improved_predictions.csv"
)

results.to_csv(results_path, index=False)

print("\nPREDICTIONS SAVED:", results_path)

print("\nIMPROVED RANDOM FOREST EXPERIMENT COMPLETED!")
