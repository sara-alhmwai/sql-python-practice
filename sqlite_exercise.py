import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
conn = sqlite3.connect("practice.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS employees")

cur.execute("""
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary REAL,
    branch TEXT,
    gender TEXT
)
""")

employees = [
    (1, "Sara", 3000, "Damascus", "f"),
    (2, "Omar", 2500, "Aleppo", "m"),
    (3, "Lina", 3200, "Damascus", "f"),
    (4, "Ali", 2800, "Homs", "m"),
    (5, "Maya", 3500, "Aleppo", "f"),
    (6, "Khaled", 2600, "Homs", "m"),
    (7, "Nour", 3100, "Damascus", "f"),
    (8, "Hadi", 2700, "Aleppo", "m"),
]

cur.executemany(
    "INSERT INTO employees (id, name, salary, branch, gender) VALUES (?, ?, ?, ?, ?)",
    employees
)

conn.commit()
df = pd.read_sql("""SELECT branch, AVG(salary) AS avg_salary 
                FROM employees 
                GROUP BY branch""", conn)
print(df)

x=df['branch']
y=df['avg_salary']
plt.bar(x,y)
plt.xlabel('Branch')
plt.ylabel('Average salary')
plt.title('Average salary by branch')
plt.grid(True)
plt.show()
conn.close()