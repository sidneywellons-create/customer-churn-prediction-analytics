# Customer Churn Power BI Data Export
# Created by Sidney Wellons

import sqlite3
from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parent.parent

database_path = project_folder / "data" / "customer_churn.db"

output_folder = project_folder / "powerbi"
output_folder.mkdir(exist_ok=True)

query = """
SELECT
    customerID,
    gender,
    SeniorCitizen,
    Partner,
    Dependents,
    tenure,
    PhoneService,
    MultipleLines,
    InternetService,
    OnlineSecurity,
    OnlineBackup,
    DeviceProtection,
    TechSupport,
    StreamingTV,
    StreamingMovies,
    Contract,
    PaperlessBilling,
    PaymentMethod,
    MonthlyCharges,
    TotalCharges,
    Churn
FROM customers
"""

# Extract customer records from SQLite
with sqlite3.connect(database_path) as connection:
    df = pd.read_sql_query(query, connection)

# Create a numeric churn indicator
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

# Create customer tenure groups
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

# Create monthly charge proxy for churned customers
df["ChurnMonthlyCharges"] = df["MonthlyCharges"].where(
    df["ChurnFlag"] == 1,
    0
)

# Export the dataset
output_path = output_folder / "customer_churn_powerbi.csv"

df.to_csv(output_path, index=False)

print("\nPOWER BI DATA EXPORT")
print("--------------------------------")
print(f"Records exported: {len(df):,}")
print(f"Columns exported: {len(df.columns)}")
print(f"Output file: {output_path.name}")
print("\nPower BI dataset created successfully!")