
# ==================================================
# SUPERMARKET SALES DATA WAREHOUSE
# STEP 4: OLAP OPERATIONS
# ==================================================

import sqlite3

# Connect to Data Warehouse
connection = sqlite3.connect(
    "data_warehouse/supermarket_dw.db"
)

cursor = connection.cursor()

print("\n======================================")
print(" SUPERMARKET OLAP ANALYSIS")
print("======================================")


# --------------------------------------------------
# 1. ROLL-UP OPERATION
# Summarize sales by year and month
# --------------------------------------------------

print("\n1. ROLL-UP: YEAR-WISE SALES")

cursor.execute("""
SELECT
    d.year,
    ROUND(SUM(f.total), 2) AS total_sales
FROM Fact_Sales f
JOIN Dim_Date d
    ON f.date_id = d.date_id
GROUP BY d.year
ORDER BY d.year
""")

for row in cursor.fetchall():
    print("Year:", row[0], "| Sales:", row[1])


print("\nMONTH-WISE SALES")

cursor.execute("""
SELECT
    d.year,
    d.month,
    ROUND(SUM(f.total), 2) AS total_sales
FROM Fact_Sales f
JOIN Dim_Date d
    ON f.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 2. DRILL-DOWN OPERATION
# Explore sales day by day
# --------------------------------------------------

print("\n2. DRILL-DOWN: DAILY SALES")

cursor.execute("""
SELECT
    d.full_date,
    ROUND(SUM(f.total), 2) AS total_sales
FROM Fact_Sales f
JOIN Dim_Date d
    ON f.date_id = d.date_id
GROUP BY d.full_date
ORDER BY d.full_date
LIMIT 10
""")

for row in cursor.fetchall():
    print("Date:", row[0], "| Sales:", row[1])


# --------------------------------------------------
# 3. SLICE OPERATION
# Analyze one branch
# --------------------------------------------------

print("\n3. SLICE: BRANCH A SALES")

cursor.execute("""
SELECT
    b.branch_name,
    ROUND(SUM(f.total), 2) AS total_sales
FROM Fact_Sales f
JOIN Dim_Branch b
    ON f.branch_id = b.branch_id
WHERE b.branch_name = 'A'
GROUP BY b.branch_name
""")

for row in cursor.fetchall():
    print("Branch:", row[0], "| Sales:", row[1])


# --------------------------------------------------
# 4. DICE OPERATION
# Analyze multiple conditions
# --------------------------------------------------

print("\n4. DICE: BRANCH A PRODUCT SALES")

cursor.execute("""
SELECT
    b.branch_name,
    p.product_line,
    ROUND(SUM(f.total), 2) AS total_sales
FROM Fact_Sales f
JOIN Dim_Branch b
    ON f.branch_id = b.branch_id
JOIN Dim_Product p
    ON f.product_id = p.product_id
WHERE b.branch_name = 'A'
AND p.product_line IN (
    'Food and beverages',
    'Sports and travel'
)
GROUP BY b.branch_name, p.product_line
ORDER BY total_sales DESC
""")

for row in cursor.fetchall():
    print(row)


connection.close()

print("\n======================================")
print(" ALL OLAP OPERATIONS COMPLETED!")
print("======================================")
