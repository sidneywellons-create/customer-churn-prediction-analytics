# Customer Churn Prediction: Executive Summary

## Project Overview
Analyzed 7,043 fictional telecommunications customer records
to identify churn patterns and develop predictive models.

## Key Findings
- Overall customer churn rate: 26.54%
- Month-to-month contract churn rate: 42.71%
- One-year contract churn rate: 11.27%
- Two-year contract churn rate: 2.83%
- Average tenure of churned customers: 17.98 months
- Average tenure of retained customers: 37.57 months

## Predictive Model
Logistic regression was selected for threshold optimization.

Selected classification threshold: 0.35

Held-out test performance:
- Accuracy: 76.44%
- Precision: 54.32%
- Recall: 70.59%
- F1-score: 0.6140

## Business Impact
Held-out test dataset:
- Actual churn monthly-charge proxy: $27,214.90
- Flagged customer monthly-charge proxy: $37,634.40
- Correctly identified churn monthly-charge proxy: $20,292.80

These amounts are historical monthly-charge proxies, not
verified lost revenue or recoverable savings.

## Recommendations
1. Investigate early-tenure customer retention.
2. Test incentives for month-to-month customers.
3. Pilot model-based outreach before wider deployment.
4. Measure campaign costs, retention outcomes, and ROI.
5. Monitor model performance and false-positive rates.

## Limitations
- The dataset is fictional and observational.
- Associations do not establish causation.
- The model does not prove which customers can be retained.
- Further validation is needed before operational deployment.