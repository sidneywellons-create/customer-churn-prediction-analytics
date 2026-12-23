# Customer Churn SQL Query Runner
# Created by Sidney Wellons

import sqlite3
from pathlib import Path
import pandas as pd

# Locate project files
project_folder = Path(__file__).resolve().parent.parent
database_path = project_folder / "data" / "customer_churn.db"
sql_path = project_folder / "sql" / "churn_analysis.sql"

# Read SQL queries
sql_script = sql_path.read_text(encoding="utf-8")

# Separate queries using semicolons
queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

# Connect to SQLite and execute queries
with sqlite3.connect(database_path) as connection:
    for number, query in enumerate(queries, start=1):
        print(f"\nSQL QUERY {number}")
        print("--------------------------------")

        result = pd.read_sql_query(query, connection)
        print(result.to_string(index=False))

print("\nAll SQL queries executed successfully!")