
# ==========================================
# SUPERMARKET SALES ANALYSIS
# BASIC BUSINESS ANALYSIS
# ==========================================

import pandas as pd

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_supermarket_sales.csv")

print("\n======================================")
print(" BASIC SUPERMARKET SALES ANALYSIS")
print("======================================")

# 1. Total Revenue
total_revenue = data["Total"].sum()
print("\n1. TOTAL REVENUE:", round(total_revenue, 2))

# 2. Average Transaction Value
average_sales = data["Total"].mean()
print("2. AVERAGE TRANSACTION VALUE:", round(average_sales, 2))

# 3. Total Quantity Sold
total_quantity = data["Quantity"].sum()
print("3. TOTAL QUANTITY SOLD:", total_quantity)

# 4. Total Gross Income
total_income = data["gross income"].sum()
print("4. TOTAL GROSS INCOME:", round(total_income, 2))

# 5. Branch-wise Sales
print("\n5. BRANCH-WISE SALES")
print(data.groupby("Branch")["Total"].sum().round(2))

# 6. Product-line-wise Sales
print("\n6. PRODUCT-LINE-WISE SALES")
print(data.groupby("Product line")["Total"].sum().round(2))

print("\n======================================")
print(" BASIC ANALYSIS COMPLETED!")
print("======================================")
