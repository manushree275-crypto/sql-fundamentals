
import sqlite3
import pandas as pd

# 1. Create in-memory database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# 2. Create sales table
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

# 3. Insert sample records
cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", [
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
])

conn.commit()

#SQL SELECT Queries

# Query 1: Display all sales records
q1 = pd.read_sql("SELECT * FROM sales", conn)
print("\n1. All Sales Records")
print(q1)

# Query 2: WHERE with AND
q2 = pd.read_sql("""
SELECT * FROM sales
WHERE region = 'North' AND amount > 40000
""", conn)
print("\n2. North Region Sales Above 40000")
print(q2)

# Query 3: WHERE with OR
q3 = pd.read_sql("""
SELECT * FROM sales
WHERE region = 'East' OR region = 'West'
""", conn)
print("\n3. East or West Region Sales")
print(q3)

# Query 4: WHERE with NOT
q4 = pd.read_sql("""
SELECT * FROM sales
WHERE NOT product = 'Laptop'
""", conn)
print("\n4. Sales Excluding Laptops")
print(q4)

# Query 5: LIKE operator
q5 = pd.read_sql("""
SELECT * FROM sales
WHERE product LIKE '%phone%'
""", conn)
print("\n5. Products Containing Phone")
print(q5)

# Query 6: IN operator
q6 = pd.read_sql("""
SELECT * FROM sales
WHERE region IN ('North', 'South')
""", conn)
print("\n6. North and South Sales")
print(q6)

# Query 7: BETWEEN operator
q7 = pd.read_sql("""
SELECT * FROM sales
WHERE amount BETWEEN 30000 AND 85000
""", conn)
print("\n7. Sales Amount Between 30000 and 85000")
print(q7)

# Query 8: IS NULL operator
q8 = pd.read_sql("""
SELECT * FROM sales
WHERE discount IS NULL
""", conn)
print("\n8. Records With Missing Discount")
print(q8)

# Query 9: Comparison operators
q9 = pd.read_sql("""
SELECT * FROM sales
WHERE quantity >= 5
""", conn)
print("\n9. Sales With Quantity Greater Than or Equal to 5")
print(q9)

# Query 10: Multiple conditions
q10 = pd.read_sql("""
SELECT * FROM sales
WHERE amount >= 30000
AND discount IS NOT NULL
AND quantity < 5
""", conn)
print("\n10. Sales With Multiple Conditions")
print(q10)

# 5. Export one result to CSV
q2.to_csv('north_sales.csv', index=False)

print("\nCSV file exported successfully!")

conn.close()
