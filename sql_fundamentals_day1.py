
import sqlite3
import pandas as pd

# Create database
conn = sqlite3.connect(':memory:')

cursor = conn.cursor()

# Create sales table
cursor.execute('''
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
''')

# Insert records
cursor.executemany(
    "INSERT INTO sales VALUES (?,?,?,?,?,?,?)",
    [
        (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
        (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
        (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
        (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
        (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
        (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
        (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
        (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
        (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
        (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
        (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
        (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
    ]
)

conn.commit()

print("Sales database created successfully!")


# =====================================
# SQL FUNDAMENTALS - 10 SELECT QUERIES
# =====================================

# Query 1: Display all sales records
q1 = pd.read_sql("SELECT * FROM sales", conn)
print("\nQUERY 1 - All Sales Records")
print(q1)

# Query 2: Sales from North region
q2 = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'", conn
)
print("\nQUERY 2 - North Region")
print(q2)

# Query 3: Sales with amount greater than 40000
q3 = pd.read_sql(
    "SELECT * FROM sales WHERE amount > 40000", conn
)
print("\nQUERY 3 - Amount Above 40000")
print(q3)

# Query 4: Laptop sales in North region (AND)
q4 = pd.read_sql(
    "SELECT * FROM sales WHERE product = 'Laptop' AND region = 'North'", conn
)
print("\nQUERY 4 - Laptop Sales in North")
print(q4)

# Query 5: Sales from North or South (OR)
q5 = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North' OR region = 'South'", conn
)
print("\nQUERY 5 - North or South Sales")
print(q5)


# Query 6: Products that are NOT Phones
q6 = pd.read_sql(
    "SELECT * FROM sales WHERE NOT product = 'Phone'", conn
)
print("\nQUERY 6 - Products Except Phones")
print(q6)

# Query 7: Products starting with 'Lap'
q7 = pd.read_sql(
    "SELECT * FROM sales WHERE product LIKE 'Lap%'", conn
)
print("\nQUERY 7 - Products Starting with Lap")
print(q7)

# Query 8: Sales from selected regions using IN
q8 = pd.read_sql(
    "SELECT * FROM sales WHERE region IN ('East', 'West')", conn
)
print("\nQUERY 8 - East and West Sales")
print(q8)

# Query 9: Sales amount between 30000 and 50000
q9 = pd.read_sql(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000", conn
)
print("\nQUERY 9 - Amount Between 30000 and 50000")
print(q9)

# Query 10: Records where discount is NULL
q10 = pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL", conn
)
print("\nQUERY 10 - Missing Discount")
print(q10)



# =====================================
# EXPORT RESULT TO CSV
# =====================================

result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

result.to_csv("north_sales.csv", index=False)

print("\nCSV exported successfully!")
print("File: north_sales.csv")


