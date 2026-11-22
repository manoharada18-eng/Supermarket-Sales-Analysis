
# ==========================================
# SUPERMARKET SALES VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_supermarket_sales.csv")

sns.set_theme(style="whitegrid")

# 1. Product Line Sales
plt.figure(figsize=(10, 6))

product_sales = data.groupby("Product line")["Total"].sum().sort_values(ascending=False)

sns.barplot(x=product_sales.values, y=product_sales.index)

plt.title("Product Line Wise Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Line")
plt.tight_layout()
plt.show()

# 2. Branch Wise Sales
plt.figure(figsize=(8, 5))

branch_sales = data.groupby("Branch")["Total"].sum()

sns.barplot(x=branch_sales.index, y=branch_sales.values)

plt.title("Branch Wise Sales")
plt.xlabel("Branch")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 3. Payment Method Distribution
plt.figure(figsize=(7, 7))

payment_count = data["Payment"].value_counts()

plt.pie(
    payment_count.values,
    labels=payment_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Payment Method Distribution")
plt.tight_layout()
plt.show()

print("All visualizations generated successfully!")
