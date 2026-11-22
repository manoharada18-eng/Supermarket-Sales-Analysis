# ==========================================
# SUPERMARKET SALES ANALYSIS
# First Data Reading Program
# ==========================================

import pandas as pd

# Load the supermarket dataset
file_path = "dataset/1000-Supermarket-Sales.csv"

data = pd.read_csv(file_path)

# Display first 5 records
print("\n========== FIRST 5 RECORDS ==========\n")
print(data.head())

# Display dataset information
print("\n========== DATASET INFORMATION ==========\n")
print(data.info())

# Display number of rows and columns
print("\n========== DATASET SIZE ==========\n")
print("Rows and Columns:", data.shape)

# Display column names
print("\n========== COLUMN NAMES ==========\n")
print(data.columns.tolist())

# Check missing values
print("\n========== MISSING VALUES ==========\n")
print(data.isnull().sum())

print("\nSUCCESS! Dataset loaded successfully!")