
# ==========================================
# SUPERMARKET SALES ANALYSIS
# RANDOM FOREST CLASSIFICATION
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
# STEP 1: LOAD DATASET
# ------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

data_path = PROJECT_DIR / "dataset" / "cleaned_supermarket_sales.csv"

data = pd.read_csv(data_path)

print("\nDATASET LOADED SUCCESSFULLY!")
print("Dataset shape:", data.shape)

# ------------------------------------------
# STEP 2: SELECT INPUT AND TARGET
# ------------------------------------------

features = [
    "Unit price",
    "Quantity",
    "Branch",
    "Gender",
    "Customer type",
    "Payment"
]

target = "Product line"

X = data[features]
y = data[target]

print("\nINPUT FEATURES:")
print(features)

print("\nTARGET CLASSES:")
print(y.unique())

# ------------------------------------------
# STEP 3: PREPARE DATA
# ------------------------------------------

numerical_features = [
    "Unit price",
    "Quantity"
]

categorical_features = [
    "Branch",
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
# STEP 4: SPLIT DATASET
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
# STEP 5: CREATE RANDOM FOREST MODEL
# ------------------------------------------

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                class_weight="balanced",
                min_samples_leaf=2,
                n_jobs=-1
            )
        )
    ]
)

# ------------------------------------------
# STEP 6: TRAIN MODEL
# ------------------------------------------

model.fit(X_train, y_train)

print("\nRANDOM FOREST MODEL TRAINED SUCCESSFULLY!")

# ------------------------------------------
# STEP 7: MAKE PREDICTIONS
# ------------------------------------------

y_pred = model.predict(X_test)

print("\nFIRST 10 ACTUAL VALUES:")
print(y_test.head(10).tolist())

print("\nFIRST 10 PREDICTED VALUES:")
print(y_pred[:10].tolist())

# ------------------------------------------
# STEP 8: MODEL ACCURACY
# ------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:")
print(f"{accuracy * 100:.2f}%")

# ------------------------------------------
# STEP 9: CLASSIFICATION REPORT
# ------------------------------------------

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

plt.title("Random Forest - Product Line Prediction")
plt.tight_layout()

chart_path = PROJECT_DIR / "models" / "random_forest_confusion_matrix.png"

plt.savefig(chart_path, dpi=300)

plt.show()

print("\nCONFUSION MATRIX SAVED:")
print(chart_path)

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

print("\nTOP 10 IMPORTANT FEATURES:")
print(importance.head(10).to_string(index=False))

# ------------------------------------------
# STEP 12: FEATURE IMPORTANCE VISUALIZATION
# ------------------------------------------

top_features = importance.head(10).sort_values(
    by="Importance"
)

plt.figure(figsize=(10, 6))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.title("Random Forest - Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Features")

plt.tight_layout()

importance_path = PROJECT_DIR / "models" / "random_forest_feature_importance.png"

plt.savefig(importance_path, dpi=300)

plt.show()

print("\nFEATURE IMPORTANCE CHART SAVED:")
print(importance_path)

print("\nRANDOM FOREST CLASSIFICATION COMPLETED!")
