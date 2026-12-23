# Customer Churn Prediction & Business Intelligence

## Project Overview

This intermediate-to-advanced data analytics project investigates customer churn using a fictional telecommunications dataset containing **7,043 customer records and 21 original attributes**.

The goal is to identify customer characteristics associated with churn, develop predictive machine learning models, evaluate their performance, and translate analytical findings into practical business recommendations.

## Business Problem

Customer cancellations can reduce recurring revenue and increase customer acquisition costs.

This project investigates three questions:

1. Which customer characteristics are associated with churn?
2. How effectively can machine learning identify customers at risk?
3. How can predictive insights support customer retention planning?

## Technologies Used

- **Python:** Data analysis and automation
- **pandas and NumPy:** Data preparation and transformation
- **Matplotlib and Seaborn:** Data visualization
- **scikit-learn:** Predictive modeling and evaluation
- **Visual Studio Code:** Development environment
- **GitHub:** Version control and portfolio documentation
- **SQLite and SQL:** CTEs, joins, window functions, and data validation
- **Power BI:** Interactive dashboards and business intelligence reporting
- **DAX:** KPI calculations and dynamic churn metrics

## Data Preparation

The project includes:

- Duplicate-record and customer-ID validation
- Missing-value investigation
- Conversion of `TotalCharges` to a numerical variable
- Treatment of 11 blank `TotalCharges` entries associated with zero-month tenure
- An 80/20 stratified training-test split
- Numerical scaling and categorical encoding through a preprocessing pipeline

The missing-charge treatment is a documented analytical assumption, not a verified billing correction.

## Exploratory Data Analysis

### Customer Churn Overview

| Metric | Result |
|---|---:|
| Total customers | 7,043 |
| Customers who churned | 1,869 |
| Overall churn rate | 26.54% |
| Customer retention rate | 73.46% |

### Churn by Contract Type

| Contract Type | Churn Rate |
|---|---:|
| Month-to-month | 42.71% |
| One year | 11.27% |
| Two year | 2.83% |

Month-to-month customers had the highest observed churn rate.

### Customer Tenure

| Customer Group | Average Tenure |
|---|---:|
| Customers who churned | 17.98 months |
| Customers who stayed | 37.57 months |

Customers who churned had substantially shorter subscription histories.

## Predictive Machine Learning

Two classification models were developed:

1. Logistic Regression
2. Random Forest

Both models were evaluated using a held-out test dataset containing 1,409 customer records.

### Initial Model Comparison

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | Approximately 81% | Approximately 80% |
| Churn precision | 66% | 67% |
| Churn recall | 56% | 51% |
| Churn F1-score | 0.60 | 0.58 |

Logistic Regression was selected for further threshold analysis because it achieved stronger churn recall and F1-score at the default threshold.

### Cross-Validation

Five-fold stratified cross-validation produced:

- Accuracy: 80.21%
- Precision: 65.29%
- Recall: 54.31%
- F1-score: 0.5923
- ROC-AUC: 0.8462

### Classification Threshold Optimization

A threshold of **0.35** was selected using training-data cross-validation to improve the balance between precision and recall, measured by F1-score.

Held-out test performance:

| Metric | Result |
|---|---:|
| Accuracy | 76.44% |
| Precision | 54.32% |
| Recall | 70.59% |
| F1-score | 0.6140 |

The optimized model correctly identified 264 of 374 customers who actually churned in the test dataset.

## Business Impact Analysis

Using monthly charges as a historical revenue proxy:

| Measure | Amount |
|---|---:|
| Actual churn monthly-charge proxy | $27,214.90 |
| Flagged customer monthly-charge proxy | $37,634.40 |
| Correctly identified churn monthly-charge proxy | $20,292.80 |

These figures are not verified revenue losses, projected savings, or estimates of recoverable revenue.

## Business Recommendations

1. Investigate onboarding and retention opportunities for newer customers.
2. Test incentives for month-to-month customers.
3. Pilot targeted outreach using churn-risk predictions.
4. Measure intervention costs, customer outcomes, and return on investment.
5. Monitor false-positive rates, recall, and model performance over time.

## SQL Analysis and Data Validation

To extend the Python-based customer churn analysis, I developed a SQLite database containing 7,043 customer records and used SQL to investigate customer retention patterns, financial exposure, and data quality.

### SQL Techniques Demonstrated

- **Common Table Expressions (CTEs):** Organized complex queries to calculate churn rates across customer contract types.
- **INNER JOINs:** Combined customer-level records with aggregated contract statistics to support customer segmentation.
- **Window Functions:** Calculated each contract category's contribution to total customer churn and monthly charges associated with churn.
- **Conditional Aggregation:** Used `CASE WHEN`, `SUM()`, and `COUNT()` to measure churn across customer groups.
- **Data Validation:** Reconciled customer counts, unique identifiers, missing values, and financial totals.

### SQL Validation Results

| Validation Metric | Result |
|---|---:|
| Total customer records | 7,043 |
| Unique customer IDs | 7,043 |
| Customers who churned | 1,869 |
| Missing TotalCharges after cleaning | 0 |
| Monthly charges reconciliation difference | $0.00 |
| Churn-related charges reconciliation difference | $0.00 |

The SQL analysis confirmed the key customer churn findings produced in Python and established consistent metrics for business reporting.

### SQL Project Files

- `sql/create_database.py`: Creates the SQLite database from the original CSV.
- `sql/churn_analysis.sql`: Contains eight analytical and validation queries.
- `sql/run_queries.py`: Executes the SQL queries and displays their results.

The SQLite database is generated locally and excluded from version control.

## Power BI Dashboard and Business Intelligence

I developed an interactive Power BI dashboard to translate customer churn analysis into actionable business insights for decision-makers.


### Dashboard Features

**Key Performance Indicators**
- Total customers: 7,043
- Churned customers: 1,869
- Overall churn rate: 26.54%

**Interactive Visualizations**
- Customer churn rate by contract type
- Customer churn rate by tenure group
- Contract type slicer
- Internet service slicer
- Dynamic KPI updates based on selected customer segments

### Business Insights

The analysis identified several patterns:

1. Month-to-month customers had the highest observed churn rate at 42.71%.
2. One-year contract customers had an 11.27% churn rate.
3. Two-year contract customers had a 2.83% churn rate.
4. Customers who churned had shorter average tenure than retained customers.
5. Interactive segmentation allows users to investigate differences in churn across contract types, internet services, and tenure groups.

These findings describe historical associations and do not establish causation.

### Power BI Project Files

- `powerbi/export_powerbi.py`: Extracts and prepares customer data from SQLite.
- `powerbi/customer_churn_powerbi.csv`: Contains the dashboard-ready dataset.
- `powerbi/Customer_Churn_Dashboard.pbix`: Contains the interactive Power BI report.

### Business Value

By integrating SQL, Python, machine learning, and Power BI, this project demonstrates an end-to-end analytics workflow:

**Data Preparation → SQL Validation → Predictive Modeling → Business Intelligence → Decision Support**

The dashboard provides an accessible way to explore customer churn patterns and identify segments for further retention analysis.

*The project uses fictional telecommunications data. Revenue-related calculations are historical monthly-charge proxies, not verified losses or projected savings.*

## Project Visualizations

### Power BI Customer Churn Dashboard
![Power BI Customer Churn Dashboard](visualizations/powerbi_dashboard.png)

### Customer Churn by Contract Type
![Customer Churn Rate By Contract Type](visualizations/contract_churn_comparison.png)

### Customer Tenure Comparison
![Customer Tenure Comparison](visualizations/customer_tenure_comparison.png)

### Customer Tenure and Contract Heatmap
![Customer Tenure and Contract Heatmap](visualizations/tenure_contract_heatmap.png)

## Project Structure

```text
customer-churn-prediction-analytics/
├── data/
│   └── WA_FnUseC_TelcoCustomerChurn.csv
├── sql/
│   ├── create_database.py
│   ├── churn_analysis.sql
│   └── run_queries.py
├── powerbi/
│   ├── export_powerbi.py
│   ├── customer_churn_powerbi.csv
│   └── Customer_Churn_Dashboard.pbix
├── reports/
│   └── executive_summary.md
├── results/
│   ├── model_comparison.csv
│   ├── optimized_model_results.csv
│   └── business_impact_analysis.csv
├── visualizations/
│   ├── customer_tenure_comparison.png
│   ├── contract_churn_comparison.png
│   └── tenure_contract_heatmap.png
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Reproduce

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Place the IBM Telco Customer Churn CSV in the `data` folder.
5. Run `python main.py`.
6. Review the generated results and visualizations.

### Reproduce the SQL Analysis

1. Run `python sql/create_database.py` to generate the SQLite database.
2. Run `python sql/run_queries.py` to execute the analytical queries.

### Reproduce the Power BI Dashboard

1. Run `python powerbi/export_powerbi.py` to generate the dashboard-ready CSV.
2. Open `powerbi/Customer_Churn_Dashboard.pbix` in Power BI Desktop.
3. If prompted, update the CSV data source path to the local project folder.
4. Refresh the report.

## Data Source and Limitations

### Dataset Source

IBM Telco Customer Churn Dataset

[View the IBM Telco Customer Churn dataset](https://github.com/IBM/watsonx-ai-samples/blob/master/cpd4.5/data/customer_churn/WA_FnUseC_TelcoCustomerChurn.csv)

The dataset is a fictional telecommunications customer dataset
used for educational analytics and predictive modeling.

### Limitations

This dataset is fictional and observational. Findings do not
establish causation, and predictive results do not demonstrate
that individual customers could have been retained.

Model evaluation uses a historical random train-test split.
Further temporal validation, monitoring, and real-world testing
would be needed before deployment.

## Author

**Sidney Wellons**

Data Analytics Graduate Student  
Southern New Hampshire University

Focus areas: SQL, Python, predictive analytics, business intelligence, and data-driven decision-making.