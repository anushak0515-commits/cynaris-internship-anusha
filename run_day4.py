
import sqlite3
import pandas as pd

# Create in-memory database
conn = sqlite3.connect(":memory:")

# Load sales dataset
data = pd.read_csv("sales_day3.csv")

# Create sales table
data.to_sql("sales", conn, if_exists="replace", index=False)

# Read Day 4 SQL file
with open("queries_day4.sql", "r") as file:
    sql_content = file.read()

# Split SQL statements
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

# Execute each query
for number, query in enumerate(queries, start=1):
    print("\n" + "=" * 45)
    print(f"QUERY {number}")
    print("=" * 45)

    try:
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))
    except Exception as error:
        print("ERROR:", error)

conn.close()
