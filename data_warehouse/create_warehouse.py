
# ==========================================
# SUPERMARKET SALES DATA WAREHOUSE
# STEP 1: CREATE SQLITE DATABASE
# ==========================================

import sqlite3
import os

print("\n======================================")
print(" SUPERMARKET DATA WAREHOUSE")
print("======================================")

# Database location
database_path = "data_warehouse/supermarket_dw.db"

# Create database connection
connection = sqlite3.connect(database_path)

print("\nSQLite database created successfully!")

# Check database connection
cursor = connection.cursor()

cursor.execute("SELECT sqlite_version()")

version = cursor.fetchone()

print("SQLite Version:", version[0])

# Close connection
connection.close()

print("\nDatabase location:", database_path)

print("\n======================================")
print(" DATABASE SETUP COMPLETED!")
print("======================================")
