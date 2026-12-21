# Customer Churn Prediction & Business Intelligence
# Created by Sidney Wellons

import pandas as pd
from pathlib import Path

# Locate the dataset inside the project folder
project_folder = Path(__file__).resolve().parent
file_path = project_folder / "data" / "WA_FnUseC_TelcoCustomerChurn.csv"

# Load the customer churn dataset
df = pd.read_csv(file_path)

# Display basic information
print("CUSTOMER CHURN ANALYTICS PROJECT")
print("--------------------------------")

print("\nDataset dimensions:")
print(df.shape)

print("\nFirst five customer records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

# ----------------------------------------
# PHASE 1: DATA QUALITY ASSESSMENT
# ----------------------------------------

print("\nDATA QUALITY ASSESSMENT")
print("--------------------------------")

# Check for missing values
print("\nMissing values by column:")
print(df.isnull().sum())

# Check for duplicate records
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check for duplicate customer IDs
print("\nDuplicate customer IDs:")
print(df["customerID"].duplicated().sum())

# Examine column data types
print("\nColumn data types:")
print(df.dtypes)

# Examine TotalCharges
print("\nTotalCharges data type:")
print(df["TotalCharges"].dtype)

# Check for blank or whitespace-only TotalCharges
blank_total_charges = (
    df["TotalCharges"].astype("string").str.strip().eq("").sum()
)

print("\nBlank TotalCharges entries:")
print(blank_total_charges)

# ----------------------------------------
# PHASE 2: INVESTIGATE MISSING CHARGES
# ----------------------------------------

print("\nINVESTIGATING BLANK TOTAL CHARGES")
print("--------------------------------")

# Identify customers with blank TotalCharges
blank_customers = df[
    df["TotalCharges"].astype("string").str.strip().eq("")
]

# Display relevant information
print(
    blank_customers[
        ["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"]
    ].to_string(index=False)
)

# Check tenure values
print("\nTenure values for affected customers:")
print(blank_customers["tenure"].value_counts())

# ----------------------------------------
# PHASE 3: DATA CLEANING
# ----------------------------------------

print("\nCLEANING TOTAL CHARGES")
print("--------------------------------")

# Convert TotalCharges from text to numeric values
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Replace missing TotalCharges with zero
# Only for customers with zero months of tenure
zero_tenure_mask = df["tenure"] == 0

df.loc[
    zero_tenure_mask & df["TotalCharges"].isna(),
    "TotalCharges"
] = 0

# Verify the cleaning results
print("\nTotalCharges data type:")
print(df["TotalCharges"].dtype)

print("\nRemaining missing TotalCharges values:")
print(df["TotalCharges"].isna().sum())

print("\nTotalCharges for customers with zero tenure:")
print(
    df.loc[
        zero_tenure_mask,
        ["customerID", "tenure", "TotalCharges"]
    ].to_string(index=False)
)

# ----------------------------------------
# PHASE 4: EXPLORATORY DATA ANALYSIS
# ----------------------------------------

print("\nCUSTOMER CHURN ANALYSIS")
print("--------------------------------")

# Count customers by churn status
churn_counts = df["Churn"].value_counts()

print("\nCustomer churn counts:")
print(churn_counts)

# Calculate the percentage of customers who churned
churn_rate = (
    df["Churn"].eq("Yes").sum() / len(df)
) * 100

print(f"\nOverall Customer Churn Rate: {churn_rate:.2f}%")

# Calculate the percentage of customers retained
retention_rate = 100 - churn_rate

print(f"Customer Retention Rate: {retention_rate:.2f}%")

# ----------------------------------------
# PHASE 5: CHURN BY CONTRACT TYPE
# ----------------------------------------

print("\nCHURN ANALYSIS BY CONTRACT TYPE")
print("--------------------------------")

# Group customers by contract type
contract_analysis = df.groupby("Contract").agg(
    Total_Customers=("customerID", "count"),
    Customers_Churned=("Churn", lambda x: (x == "Yes").sum())
)

# Calculate churn rate for each contract type
contract_analysis["Churn_Rate"] = (
    contract_analysis["Customers_Churned"]
    / contract_analysis["Total_Customers"]
) * 100

# Round percentages to two decimal places
contract_analysis["Churn_Rate"] = (
    contract_analysis["Churn_Rate"].round(2)
)

# Display results
print(contract_analysis)

# ----------------------------------------
# PHASE 6: MONTHLY CHARGES ANALYSIS
# ----------------------------------------

print("\nMONTHLY CHARGES AND CUSTOMER CHURN")
print("--------------------------------")

# Calculate average monthly charges by churn status
monthly_charges_analysis = df.groupby("Churn").agg(
    Total_Customers=("customerID", "count"),
    Average_Monthly_Charges=("MonthlyCharges", "mean"),
    Median_Monthly_Charges=("MonthlyCharges", "median")
)

# Round the financial values
monthly_charges_analysis = monthly_charges_analysis.round(2)

# Display results
print(monthly_charges_analysis)

# ----------------------------------------
# PHASE 7: VERIFY MONTHLY CHARGES
# ----------------------------------------

print("\nVERIFYING MONTHLY CHARGES")
print("--------------------------------")

for churn_status in ["Yes", "No"]:
    customers = df[df["Churn"] == churn_status]

    print(f"\nChurn Status: {churn_status}")
    print(f"Number of Customers: {len(customers)}")
    print(
        f"Average Monthly Charges: "
        f"${customers['MonthlyCharges'].mean():.2f}"
    )
    print(
        f"Median Monthly Charges: "
        f"${customers['MonthlyCharges'].median():.2f}"
    )

    print("\nFINAL MONTHLY CHARGES CHECK")

print(
    df.groupby("Churn")["MonthlyCharges"]
    .agg(["count", "mean", "median"])
    .round(2)
)

# ----------------------------------------
# PHASE 8: CUSTOMER TENURE ANALYSIS
# ----------------------------------------

print("\nCUSTOMER TENURE ANALYSIS")
print("--------------------------------")

# Compare customer tenure by churn status
tenure_analysis = df.groupby("Churn").agg(
    Total_Customers=("customerID", "count"),
    Average_Tenure=("tenure", "mean"),
    Median_Tenure=("tenure", "median")
)

# Round the results
tenure_analysis = tenure_analysis.round(2)

print(tenure_analysis)

# ----------------------------------------
# PHASE 9: CUSTOMER TENURE VISUALIZATION
# ----------------------------------------

import matplotlib.pyplot as plt

# Calculate average tenure by churn status
average_tenure = (
    df.groupby("Churn")["tenure"]
    .mean()
    .reindex(["No", "Yes"])
)

# Create the chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    ["Stayed", "Churned"],
    average_tenure.values,
    color=["steelblue", "coral"]
)

plt.title("Average Customer Tenure by Churn Status")
plt.xlabel("Customer Status")
plt.ylabel("Average Tenure (Months)")

# Add values above bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.1f}",
        ha="center"
    )

plt.ylim(0, 45)
plt.tight_layout()

# Save the chart to the visualizations folder
plt.savefig(
    "visualizations/customer_tenure_comparison.png",
    dpi=300
)

plt.show()

# ----------------------------------------
# PHASE 10: CONTRACT TYPE VISUALIZATION
# ----------------------------------------

from pathlib import Path

# Calculate churn rates by contract type
contract_churn = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reindex(["Month-to-month", "One year", "Two year"])
)

# Create the chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    contract_churn.index,
    contract_churn.values,
    color=["coral", "goldenrod", "seagreen"]
)

plt.title("Customer Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

# Display percentage labels above each bar
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}%",
        ha="center"
    )

plt.ylim(0, 50)
plt.tight_layout()

# Save chart in the project visualizations folder
output_folder = Path(__file__).resolve().parent / "visualizations"
output_folder.mkdir(exist_ok=True)

plt.savefig(
    output_folder / "contract_churn_comparison.png",
    dpi=300
)

plt.show()

# ----------------------------------------
# PHASE 11: TENURE AND CONTRACT ANALYSIS
# ----------------------------------------

import seaborn as sns

# Create tenure groups
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

# Calculate churn rates by tenure and contract
tenure_contract_analysis = (
    df.groupby(
        ["TenureGroup", "Contract"],
        observed=True
    )["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .unstack()
)

print("\nCHURN RATE BY TENURE AND CONTRACT")
print(tenure_contract_analysis.round(2))

# Create a heatmap
plt.figure(figsize=(10, 6))

sns.heatmap(
    tenure_contract_analysis,
    annot=True,
    fmt=".1f",
    cmap="YlOrRd",
    vmin=0,
    vmax=100,
    cbar_kws={"label": "Churn Rate (%)"}
)

plt.title("Customer Churn Rate by Tenure and Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Customer Tenure")

plt.tight_layout()

# Save the visualization
plt.savefig(
    output_folder / "tenure_contract_heatmap.png",
    dpi=300
)

plt.show()

# ----------------------------------------
# PHASE 12: VALIDATE CUSTOMER SEGMENTS
# ----------------------------------------

print("\nCUSTOMER COUNTS BY TENURE AND CONTRACT")
print("--------------------------------")

# Count customers in each segment
segment_counts = (
    df.groupby(
        ["TenureGroup", "Contract"],
        observed=True
    )["customerID"]
    .count()
    .unstack(fill_value=0)
)

print(segment_counts)

# Identify segments with fewer than 30 customers
print("\nSEGMENTS WITH FEWER THAN 30 CUSTOMERS")

small_segments = segment_counts.stack()
small_segments = small_segments[small_segments < 30]

if small_segments.empty:
    print("No segments contain fewer than 30 customers.")
else:
    print(small_segments)

    # ----------------------------------------
# PHASE 13: MACHINE LEARNING DATA SPLIT
# ----------------------------------------

from sklearn.model_selection import train_test_split

print("\nPREPARING MACHINE LEARNING DATA")
print("--------------------------------")

# Create target variable
# 1 = Customer churned
# 0 = Customer stayed
y = df["Churn"].map({"Yes": 1, "No": 0})

# Select customer features
# Exclude customer ID, target, and EDA-only tenure grouping
X = df.drop(
    columns=["customerID", "Churn", "TenureGroup"]
)

# Split into training and testing datasets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

print("\nTraining churn rate:")
print(f"{y_train.mean() * 100:.2f}%")

print("\nTesting churn rate:")
print(f"{y_test.mean() * 100:.2f}%")

# ----------------------------------------
# PHASE 14: MACHINE LEARNING PREPROCESSING
# ----------------------------------------

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

print("\nBUILDING PREPROCESSING PIPELINE")
print("--------------------------------")

# Identify numerical and categorical columns
numeric_features = X_train.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X_train.select_dtypes(
    include=["object", "string", "category"]
).columns.tolist()

print("\nNumerical features:")
print(numeric_features)

print("\nCategorical features:")
print(categorical_features)

# Prepare numerical data
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Prepare categorical data
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing steps
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

print("\nPreprocessing pipeline created successfully!")

# ----------------------------------------
# PHASE 15: LOGISTIC REGRESSION MODEL
# ----------------------------------------

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

print("\nTRAINING LOGISTIC REGRESSION MODEL")
print("--------------------------------")

# Combine preprocessing and model
logistic_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
])

# Train the model using training data only
logistic_model.fit(X_train, y_train)

print("\nLogistic regression model trained successfully!")

# Generate predictions for the test dataset
y_pred_logistic = logistic_model.predict(X_test)

print("\nFirst 10 predictions:")
print(y_pred_logistic[:10])

# Generate churn probabilities
y_prob_logistic = logistic_model.predict_proba(X_test)[:, 1]

print("\nFirst 10 churn probabilities:")
print(y_prob_logistic[:10].round(3))

# ----------------------------------------
# PHASE 16: LOGISTIC REGRESSION EVALUATION
# ----------------------------------------

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

print("\nLOGISTIC REGRESSION MODEL EVALUATION")
print("--------------------------------")

# Calculate performance metrics
accuracy = accuracy_score(y_test, y_pred_logistic)
precision = precision_score(y_test, y_pred_logistic)
recall = recall_score(y_test, y_pred_logistic)
f1 = f1_score(y_test, y_pred_logistic)
roc_auc = roc_auc_score(y_test, y_prob_logistic)

print(f"\nAccuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")
print(f"ROC-AUC:   {roc_auc:.4f}")

# Detailed classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred_logistic))

# Confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred_logistic))

# ----------------------------------------
# PHASE 17: RANDOM FOREST MODEL
# ----------------------------------------

from sklearn.ensemble import RandomForestClassifier

print("\nTRAINING RANDOM FOREST MODEL")
print("--------------------------------")

# Create the Random Forest pipeline
random_forest_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        min_samples_leaf=5,
        n_jobs=-1
    ))
])

# Train on training data only
random_forest_model.fit(X_train, y_train)

print("\nRandom Forest model trained successfully!")

# Generate predictions
y_pred_rf = random_forest_model.predict(X_test)

# Generate churn probabilities
y_prob_rf = random_forest_model.predict_proba(X_test)[:, 1]

# Evaluate the model
print("\nRANDOM FOREST EVALUATION")

print(f"Accuracy:  {accuracy_score(y_test, y_pred_rf):.4f}")
print(f"Precision: {precision_score(y_test, y_pred_rf):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred_rf):.4f}")
print(f"F1-score:  {f1_score(y_test, y_pred_rf):.4f}")
print(f"ROC-AUC:   {roc_auc_score(y_test, y_prob_rf):.4f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred_rf))

# ----------------------------------------
# PHASE 18: MODEL COMPARISON
# ----------------------------------------

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

from pathlib import Path
import pandas as pd

print("\nMODEL PERFORMANCE COMPARISON")
print("--------------------------------")

results = pd.DataFrame([
    {
        "Model": "Logistic Regression",
        "Accuracy": accuracy_score(y_test, y_pred_logistic),
        "Precision": precision_score(y_test, y_pred_logistic),
        "Recall": recall_score(y_test, y_pred_logistic),
        "F1_Score": f1_score(y_test, y_pred_logistic),
        "ROC_AUC": roc_auc_score(y_test, y_prob_logistic)
    },
    {
        "Model": "Random Forest",
        "Accuracy": accuracy_score(y_test, y_pred_rf),
        "Precision": precision_score(y_test, y_pred_rf),
        "Recall": recall_score(y_test, y_pred_rf),
        "F1_Score": f1_score(y_test, y_pred_rf),
        "ROC_AUC": roc_auc_score(y_test, y_prob_rf)
    }
])

print(results.round(4).to_string(index=False))

# Save comparison results
results_folder = Path(__file__).resolve().parent / "results"
results_folder.mkdir(exist_ok=True)

results.to_csv(
    results_folder / "model_comparison.csv",
    index=False
)

print("\nModel comparison saved successfully!")

# ----------------------------------------
# PHASE 19: CROSS-VALIDATION
# ----------------------------------------

from sklearn.model_selection import StratifiedKFold, cross_validate

print("\nLOGISTIC REGRESSION CROSS-VALIDATION")
print("--------------------------------")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc"
}

cv_results = cross_validate(
    logistic_model,
    X_train,
    y_train,
    cv=cv,
    scoring=scoring,
    n_jobs=-1
)

print("\nAverage Cross-Validation Results:")

for metric in scoring:
    scores = cv_results[f"test_{metric}"]

    print(
        f"{metric}: {scores.mean():.4f} "
        f"(+/- {scores.std():.4f})"
    )

    # ----------------------------------------
# PHASE 20: CLASSIFICATION THRESHOLD ANALYSIS
# ----------------------------------------

from sklearn.model_selection import cross_val_predict
from sklearn.metrics import precision_score, recall_score, f1_score

print("\nCLASSIFICATION THRESHOLD ANALYSIS")
print("--------------------------------")

# Out-of-fold probabilities from training data only
cv_probabilities = cross_val_predict(
    logistic_model,
    X_train,
    y_train,
    cv=cv,
    method="predict_proba",
    n_jobs=-1
)[:, 1]

threshold_results = []

for threshold in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]:

    predictions = (
        cv_probabilities >= threshold
    ).astype(int)

    threshold_results.append({
        "Threshold": threshold,
        "Precision": precision_score(y_train, predictions),
        "Recall": recall_score(y_train, predictions),
        "F1_Score": f1_score(y_train, predictions)
    })

threshold_df = pd.DataFrame(threshold_results)

print(threshold_df.round(4).to_string(index=False))

# Select threshold with highest training CV F1-score
best_row = threshold_df.loc[
    threshold_df["F1_Score"].idxmax()
]

best_threshold = float(best_row["Threshold"])

print(f"\nBest threshold by CV F1-score: {best_threshold:.2f}")    # ----------------------------------------

# ----------------------------------------
# PHASE 21: FINAL THRESHOLD EVALUATION
# ----------------------------------------

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

print("\nOPTIMIZED LOGISTIC REGRESSION TEST RESULTS")
print("--------------------------------")

# Apply the selected threshold to held-out test probabilities
optimized_predictions = (
    y_prob_logistic >= best_threshold
).astype(int)

print(f"\nSelected threshold: {best_threshold:.2f}")

print(
    f"Accuracy: "
    f"{accuracy_score(y_test, optimized_predictions):.4f}"
)

print(
    f"Precision: "
    f"{precision_score(y_test, optimized_predictions):.4f}"
)

print(
    f"Recall: "
    f"{recall_score(y_test, optimized_predictions):.4f}"
)

print(
    f"F1-score: "
    f"{f1_score(y_test, optimized_predictions):.4f}"
)

print("\nClassification Report:")
print(classification_report(y_test, optimized_predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, optimized_predictions))

# ----------------------------------------
# PHASE 22: SAVE OPTIMIZED MODEL RESULTS
# ----------------------------------------

optimized_results = pd.DataFrame([{
    "Model": "Logistic Regression - Optimized",
    "Threshold": best_threshold,
    "Accuracy": accuracy_score(y_test, optimized_predictions),
    "Precision": precision_score(y_test, optimized_predictions),
    "Recall": recall_score(y_test, optimized_predictions),
    "F1_Score": f1_score(y_test, optimized_predictions),
    "ROC_AUC": roc_auc_score(y_test, y_prob_logistic)
}])

optimized_results.to_csv(
    results_folder / "optimized_model_results.csv",
    index=False
)

print("\nOptimized model results saved successfully!")

# ----------------------------------------
# PHASE 23: BUSINESS IMPACT ANALYSIS
# ----------------------------------------

print("\nCUSTOMER CHURN BUSINESS IMPACT")
print("--------------------------------")

# Work with held-out test customers
business_results = X_test[
    ["MonthlyCharges", "tenure", "Contract"]
].copy()

business_results["Actual_Churn"] = y_test
business_results["Predicted_Churn"] = optimized_predictions
business_results["Churn_Probability"] = y_prob_logistic

# Revenue proxy for customers who actually churned
actual_churn_revenue = business_results.loc[
    business_results["Actual_Churn"] == 1,
    "MonthlyCharges"
].sum()

# Revenue proxy for customers flagged by the model
flagged_revenue = business_results.loc[
    business_results["Predicted_Churn"] == 1,
    "MonthlyCharges"
].sum()

# Revenue proxy for correctly identified churners
identified_churn_revenue = business_results.loc[
    (business_results["Actual_Churn"] == 1) &
    (business_results["Predicted_Churn"] == 1),
    "MonthlyCharges"
].sum()

print(f"\nActual churn revenue proxy: ${actual_churn_revenue:,.2f}")
print(f"Flagged customer revenue proxy: ${flagged_revenue:,.2f}")
print(f"Correctly identified churn revenue proxy: ${identified_churn_revenue:,.2f}")

# Save customer-level test results
business_results.to_csv(
    results_folder / "business_impact_analysis.csv",
    index=False
)

print("\nBusiness impact analysis saved successfully!")