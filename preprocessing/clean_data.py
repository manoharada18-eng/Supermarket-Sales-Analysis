
# ==========================================
# SUPERMARKET SALES ANALYSIS SYSTEM
# DATA PREPROCESSING
# ==========================================

import pandas as pd
import os

print("\n======================================")
print(" SUPERMARKET DATA PREPROCESSING")
print("======================================")

# 1. Load original dataset
file_path = "dataset/1000-Supermarket-Sales.csv"
data = pd.read_csv(file_path)

print("\nOriginal dataset shape:", data.shape)

# 2. Check duplicate records
duplicates = data.duplicated().sum()
print("\nDuplicate records found:", duplicates)

# 3. Remove duplicate records
data = data.drop_duplicates()

# 4. Convert Date column into datetime
data["Date"] = pd.to_datetime(
    data["Date"],
    errors="coerce",
    dayfirst=False
)

# 5. Convert Time column into time format
data["Time"] = pd.to_datetime(
    data["Time"],
    format="%H:%M",
    errors="coerce"
).dt.time

# 6. Check missing values after conversion
print("\nMissing values after conversion:")
print(data.isnull().sum())

# 7. Check final dataset shape
print("\nCleaned dataset shape:", data.shape)

# 8. Create output folder if necessary
os.makedirs("dataset", exist_ok=True)

# 9. Save cleaned dataset separately
output_path = "dataset/cleaned_supermarket_sales.csv"
data.to_csv(output_path, index=False)

print("\n======================================")
print(" DATA PREPROCESSING COMPLETED!")
print("======================================")
print("Cleaned dataset saved at:", output_path)
