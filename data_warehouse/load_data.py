
# ==================================================
# SUPERMARKET SALES DATA WAREHOUSE
# STEP 3: LOAD DATA INTO STAR SCHEMA
# ==================================================

import sqlite3
import pandas as pd

print("\n======================================")
print(" LOADING DATA INTO DATA WAREHOUSE")
print("======================================")

# 1. Load cleaned dataset
csv_path = "dataset/cleaned_supermarket_sales.csv"

data = pd.read_csv(csv_path)

# 2. Connect to SQLite database
connection = sqlite3.connect(
    "data_warehouse/supermarket_dw.db"
)

connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

# Prevent duplicate fact records when rerunning
cursor.execute("DELETE FROM Fact_Sales")

# 3. Load Date Dimension
for date_value in data["Date"].dropna().unique():

    date = pd.to_datetime(date_value)

    cursor.execute("""
        INSERT OR IGNORE INTO Dim_Date
        (full_date, day, month, year, day_name)
        VALUES (?, ?, ?, ?, ?)
    """, (
        date.strftime("%Y-%m-%d"),
        date.day,
        date.month,
        date.year,
        date.day_name()
    ))

# 4. Load Product Dimension
for product in data["Product line"].dropna().unique():

    cursor.execute("""
        INSERT OR IGNORE INTO Dim_Product (product_line)
        VALUES (?)
    """, (product,))

# 5. Load Branch Dimension
for _, row in data[["Branch", "City"]].drop_duplicates().iterrows():

    cursor.execute("""
        INSERT OR IGNORE INTO Dim_Branch
        (branch_name, city)
        VALUES (?, ?)
    """, (row["Branch"], row["City"]))

# 6. Load Customer Dimension
for _, row in data[
    ["Customer type", "Gender"]
].drop_duplicates().iterrows():

    cursor.execute("""
        INSERT OR IGNORE INTO Dim_Customer
        (customer_type, gender)
        VALUES (?, ?)
    """, (row["Customer type"], row["Gender"]))

# 7. Load Payment Dimension
for payment in data["Payment"].dropna().unique():

    cursor.execute("""
        INSERT OR IGNORE INTO Dim_Payment
        (payment_method)
        VALUES (?)
    """, (payment,))

# 8. Create lookup dictionaries
date_lookup = dict(cursor.execute(
    "SELECT full_date, date_id FROM Dim_Date"
).fetchall())

product_lookup = dict(cursor.execute(
    "SELECT product_line, product_id FROM Dim_Product"
).fetchall())

branch_lookup = {
    (branch, city): branch_id
    for branch, city, branch_id in cursor.execute(
        "SELECT branch_name, city, branch_id FROM Dim_Branch"
    ).fetchall()
}

customer_lookup = {
    (customer_type, gender): customer_id
    for customer_type, gender, customer_id in cursor.execute(
        "SELECT customer_type, gender, customer_id FROM Dim_Customer"
    ).fetchall()
}

payment_lookup = dict(cursor.execute(
    "SELECT payment_method, payment_id FROM Dim_Payment"
).fetchall())

# 9. Load Fact Sales Table
for _, row in data.iterrows():

    date_key = pd.to_datetime(row["Date"]).strftime("%Y-%m-%d")

    cursor.execute("""
        INSERT INTO Fact_Sales (
            invoice_id,
            date_id,
            product_id,
            branch_id,
            customer_id,
            payment_id,
            unit_price,
            quantity,
            tax,
            total,
            cogs,
            gross_income,
            rating
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        row["Invoice ID"],
        date_lookup[date_key],
        product_lookup[row["Product line"]],
        branch_lookup[(row["Branch"], row["City"])],
        customer_lookup[(row["Customer type"], row["Gender"])],
        payment_lookup[row["Payment"]],
        row["Unit price"],
        row["Quantity"],
        row["Tax 5%"],
        row["Total"],
        row["cogs"],
        row["gross income"],
        row["Rating"]
    ))

# 10. Save all changes
connection.commit()

# 11. Display loading results
print("\nDATA LOADING RESULTS")

tables = [
    "Dim_Date",
    "Dim_Product",
    "Dim_Branch",
    "Dim_Customer",
    "Dim_Payment",
    "Fact_Sales"
]

for table in tables:

    count = cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} records")

connection.close()

print("\n======================================")
print(" DATA WAREHOUSE LOADING COMPLETED!")
print("======================================")
