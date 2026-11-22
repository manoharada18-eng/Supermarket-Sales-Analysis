
# ==========================================
# SUPERMARKET SALES ANALYSIS
# K-MEANS TRANSACTION CLUSTERING
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

# ------------------------------------------
# STEP 1: LOAD CLEANED DATASET
# ------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

data_path = PROJECT_DIR / "dataset" / "cleaned_supermarket_sales.csv"

data = pd.read_csv(data_path)

print("\nDATASET LOADED SUCCESSFULLY!")
print("Dataset shape:", data.shape)

# ------------------------------------------
# STEP 2: SELECT FEATURES
# ------------------------------------------

features = [
    "Unit price",
    "Quantity",
    "Total",
    "gross income",
    "Rating"
]

X = data[features].copy()

print("\nFEATURES SELECTED:")
print(X.head())

# ------------------------------------------
# STEP 3: FEATURE SCALING
# ------------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\nFEATURE SCALING COMPLETED!")

# ------------------------------------------
# STEP 4: FIND SUITABLE CLUSTER COUNT
# ------------------------------------------

inertias = []
silhouette_scores = []

k_values = range(2, 7)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    inertias.append(model.inertia_)

    score = silhouette_score(X_scaled, labels)

    silhouette_scores.append(score)

    print(
        f"K = {k} | "
        f"Inertia = {model.inertia_:.2f} | "
        f"Silhouette Score = {score:.4f}"
    )

# Choose the candidate with the highest silhouette score
best_k = list(k_values)[silhouette_scores.index(max(silhouette_scores))]

print("\nBEST CANDIDATE CLUSTER COUNT:", best_k)

# ------------------------------------------
# STEP 5: TRAIN FINAL K-MEANS MODEL
# ------------------------------------------

final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

data["Cluster"] = final_model.fit_predict(X_scaled)

print("\nK-MEANS MODEL TRAINED SUCCESSFULLY!")

# ------------------------------------------
# STEP 6: CLUSTER DISTRIBUTION
# ------------------------------------------

print("\nTRANSACTION COUNT IN EACH CLUSTER:")

print(data["Cluster"].value_counts().sort_index())

# ------------------------------------------
# STEP 7: CLUSTER ANALYSIS
# ------------------------------------------

print("\nAVERAGE VALUES IN EACH CLUSTER:")

cluster_analysis = data.groupby("Cluster")[features].mean()

print(cluster_analysis.round(2))

# ------------------------------------------
# STEP 8: SAVE CLUSTERED DATASET
# ------------------------------------------

output_path = PROJECT_DIR / "dataset" / "clustered_supermarket_sales.csv"

data.to_csv(output_path, index=False)

print("\nCLUSTERED DATASET SAVED:")
print(output_path)

# ------------------------------------------
# STEP 9: VISUALIZE CLUSTERS USING PCA
# ------------------------------------------

pca = PCA(n_components=2)

reduced_data = pca.fit_transform(X_scaled)

plt.figure(figsize=(10, 6))

scatter = plt.scatter(
    reduced_data[:, 0],
    reduced_data[:, 1],
    c=data["Cluster"],
    cmap="viridis",
    s=35,
    alpha=0.7
)

plt.title("K-Means Transaction Clustering")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.colorbar(scatter, label="Cluster")

plt.tight_layout()

chart_path = PROJECT_DIR / "models" / "transaction_clusters.png"

plt.savefig(chart_path, dpi=300)

plt.show()

print("\nCLUSTER VISUALIZATION SAVED:")
print(chart_path)

# ------------------------------------------
# STEP 10: MODEL EVALUATION
# ------------------------------------------

final_score = silhouette_score(X_scaled, data["Cluster"])

print("\nMODEL EVALUATION")
print("------------------------------")
print("Number of clusters:", best_k)
print("Silhouette score:", round(final_score, 4))

print("\nTRANSACTION CLUSTERING COMPLETED!")
