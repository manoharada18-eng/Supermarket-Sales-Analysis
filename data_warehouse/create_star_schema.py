
# ==========================================
# SUPERMARKET SALES DATA WAREHOUSE
# STEP 2: CREATE STAR SCHEMA
# ==========================================

import sqlite3

# Connect to existing database
connection = sqlite3.connect(
    "data_warehouse/supermarket_dw.db"
)

cursor = connection.cursor()

# 1. DATE DIMENSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dim_Date (
    date_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_date TEXT UNIQUE,
    day INTEGER,
    month INTEGER,
    year INTEGER,
    day_name TEXT
)
""")

# 2. PRODUCT DIMENSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dim_Product (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_line TEXT UNIQUE
)
""")

# 3. BRANCH DIMENSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dim_Branch (
    branch_id INTEGER PRIMARY KEY AUTOINCREMENT,
    branch_name TEXT UNIQUE,
    city TEXT
)
""")

# 4. CUSTOMER DIMENSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dim_Customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_type TEXT,
    gender TEXT,
    UNIQUE(customer_type, gender)
)
""")

# 5. PAYMENT DIMENSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dim_Payment (
    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    payment_method TEXT UNIQUE
)
""")

# 6. FACT SALES TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS Fact_Sales (
    sales_id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id TEXT,
    date_id INTEGER,
    product_id INTEGER,
    branch_id INTEGER,
    customer_id INTEGER,
    payment_id INTEGER,
    unit_price REAL,
    quantity INTEGER,
    tax REAL,
    total REAL,
    cogs REAL,
    gross_income REAL,
    rating REAL,

    FOREIGN KEY (date_id) REFERENCES Dim_Date(date_id),
    FOREIGN KEY (product_id) REFERENCES Dim_Product(product_id),
    FOREIGN KEY (branch_id) REFERENCES Dim_Branch(branch_id),
    FOREIGN KEY (customer_id) REFERENCES Dim_Customer(customer_id),
    FOREIGN KEY (payment_id) REFERENCES Dim_Payment(payment_id)
)
""")

# Commit changes
connection.commit()

# Display created tables
cursor.execute("""
SELECT name FROM sqlite_master
WHERE type = 'table'
ORDER BY name
""")

print("\n======================================")
print(" STAR SCHEMA TABLES CREATED")
print("======================================")

for table in cursor.fetchall():
    print("Table:", table[0])

connection.close()

print("\nSTAR SCHEMA CREATED SUCCESSFULLY!")
