# SQL with Python Practice

Two small exercises connecting SQL databases to Python, pandas, and charts.

## What's inside
- mysql_exercise.py: connects to a MySQL database, reads a table with pandas, runs a GROUP BY query, and plots the result.
- sqlite_exercise.py: creates a SQLite database, inserts data, reads it with pandas, runs a GROUP BY query, and plots the result.

## How to run
1. Install the libraries: pip install pandas matplotlib mysql-connector-python
2. SQLite exercise: python sqlite_exercise.py (no setup needed)
3. MySQL exercise: requires a running MySQL server with a table named employee. The script asks for the password when it runs.