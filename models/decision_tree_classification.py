
# ==========================================
# SUPERMARKET SALES ANALYSIS
# DECISION TREE CLASSIFICATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier, plot_tree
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
# STEP 2: SELECT FEATURES AND TARGET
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

print("\nINPUT FEATURES:")
print(features)

print("\nTARGET:", target)

# ------------------------------------------
# STEP 3: PREPROCESS CATEGORICAL DATA
# ------------------------------------------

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
# STEP 5: CREATE DECISION TREE
# ------------------------------------------

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            DecisionTreeClassifier(
                criterion="gini",
                max_depth=5,
                min_samples_split=10,
                min_samples_leaf=5,
                class_weight="balanced",
                random_state=42
            )
        )
    ]
)

# ------------------------------------------
# STEP 6: TRAIN MODEL
# ------------------------------------------

model.fit(X_train, y_train)

print("\nDECISION TREE TRAINED SUCCESSFULLY!")

# ------------------------------------------
# STEP 7: MAKE PREDICTIONS
# ------------------------------------------

y_pred = model.predict(X_test)

print("\nFIRST 10 ACTUAL VALUES:")
print(y_test.head(10).tolist())

print("\nFIRST 10 PREDICTED VALUES:")
print(y_pred[:10].tolist())

# ------------------------------------------
# STEP 8: ACCURACY
# ------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nDECISION TREE ACCURACY:")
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

plt.title("Decision Tree - Product Line Classification")
plt.tight_layout()

confusion_path = (
    PROJECT_DIR /
    "models" /
    "decision_tree_confusion_matrix.png"
)

plt.savefig(confusion_path, dpi=300)
plt.show()

print("\nCONFUSION MATRIX SAVED:")
print(confusion_path)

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
# STEP 12: FEATURE IMPORTANCE CHART
# ------------------------------------------

top_features = importance.head(10).sort_values(
    by="Importance"
)

plt.figure(figsize=(10, 6))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.title("Decision Tree Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Features")

plt.tight_layout()

importance_path = (
    PROJECT_DIR /
    "models" /
    "decision_tree_feature_importance.png"
)

plt.savefig(importance_path, dpi=300)
plt.show()

print("\nFEATURE IMPORTANCE SAVED:")
print(importance_path)

# ------------------------------------------
# STEP 13: VISUALIZE DECISION TREE
# ------------------------------------------

plt.figure(figsize=(22, 12))

plot_tree(
    classifier,
    feature_names=feature_names,
    class_names=classifier.classes_,
    filled=True,
    rounded=True,
    fontsize=7
)

plt.title("Decision Tree Structure")

tree_path = (
    PROJECT_DIR /
    "models" /
    "decision_tree_structure.png"
)

plt.savefig(tree_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nDECISION TREE STRUCTURE SAVED:")
print(tree_path)

print("\nDECISION TREE CLASSIFICATION COMPLETED!")
