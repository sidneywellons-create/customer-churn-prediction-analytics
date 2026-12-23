# Customer Churn SQL Database Setup
# Created by Sidney Wellons

import sqlite3
from pathlib import Path
import pandas as pd

# Locate the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Locate the original CSV dataset
csv_path = (
    project_folder
    / "data"
    / "WA_FnUseC_TelcoCustomerChurn.csv"
)

# Set database location
database_path = project_folder / "data" / "customer_churn.db"

# Load the dataset
df = pd.read_csv(csv_path)

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Apply our documented cleaning assumption
mask = (df["tenure"] == 0) & df["TotalCharges"].isna()
df.loc[mask, "TotalCharges"] = 0

# Create SQLite database
with sqlite3.connect(database_path) as connection:
    df.to_sql(
        "customers",
        connection,
        if_exists="replace",
        index=False
    )

    customer_count = connection.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

print("\nCUSTOMER CHURN SQL DATABASE")
print("--------------------------------")
print(f"Database created: {database_path.name}")
print(f"Customer records: {customer_count:,}")
print(f"Database location: {database_path}")