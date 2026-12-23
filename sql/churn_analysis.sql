-- Customer Churn SQL Analysis
-- Created by Sidney Wellons

-- QUERY 1: Count all customer records
SELECT COUNT(*) AS total_customers
FROM customers;

-- QUERY 2: Count customers by churn status
SELECT
    Churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Churn;

-- QUERY 3: Calculate overall churn rate
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS churned_customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS churn_rate_percent
FROM customers;

-- QUERY 4: Customer churn by contract type using a CTE

WITH contract_summary AS (
    SELECT
        Contract,
        COUNT(*) AS total_customers,
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) AS churned_customers
    FROM customers
    GROUP BY Contract
)

SELECT
    Contract,
    total_customers,
    churned_customers,
    ROUND(
        100.0 * churned_customers / total_customers,
        2
    ) AS churn_rate_percent
FROM contract_summary
ORDER BY churn_rate_percent DESC;

-- QUERY 5: Contribution of each contract type to total churn
-- Demonstrates CTEs and SQL window functions

WITH contract_churn AS (
    SELECT
        Contract,
        COUNT(*) AS total_customers,
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) AS churned_customers
    FROM customers
    GROUP BY Contract
)

SELECT
    Contract,
    total_customers,
    churned_customers,

    ROUND(
        100.0 * churned_customers / total_customers,
        2
    ) AS churn_rate_percent,

    ROUND(
        100.0 * churned_customers
        / NULLIF(SUM(churned_customers) OVER (), 0),
        2
    ) AS share_of_total_churn_percent

FROM contract_churn
ORDER BY churned_customers DESC;

-- QUERY 6: Customer segmentation using a JOIN and CTE

WITH contract_summary AS (
    SELECT
        Contract,
        COUNT(*) AS total_customers,
        ROUND(
            100.0 * SUM(
                CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
            ) / COUNT(*),
            2
        ) AS contract_churn_rate
    FROM customers
    GROUP BY Contract
)

SELECT
    c.customerID,
    c.Contract,
    c.tenure,
    c.MonthlyCharges,
    c.Churn,
    s.contract_churn_rate,

    CASE
        WHEN s.contract_churn_rate >= 30 THEN 'High'
        WHEN s.contract_churn_rate >= 10 THEN 'Moderate'
        ELSE 'Low'
    END AS segment_risk_level

FROM customers AS c

INNER JOIN contract_summary AS s
    ON c.Contract = s.Contract

ORDER BY
    s.contract_churn_rate DESC,
    c.MonthlyCharges DESC

LIMIT 20;

-- QUERY 7: Monthly revenue exposure by contract type

WITH revenue_summary AS (
    SELECT
        Contract,
        COUNT(*) AS total_customers,

        SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) AS churned_customers,

        ROUND(
            SUM(MonthlyCharges),
            2
        ) AS total_monthly_charges,

        ROUND(
            SUM(
                CASE
                    WHEN Churn = 'Yes'
                    THEN MonthlyCharges
                    ELSE 0
                END
            ),
            2
        ) AS churn_monthly_charges

    FROM customers
    GROUP BY Contract
)

SELECT
    Contract,
    total_customers,
    churned_customers,
    total_monthly_charges,
    churn_monthly_charges,

    ROUND(
        100.0 * churn_monthly_charges
        / NULLIF(SUM(churn_monthly_charges) OVER (), 0),
        2
    ) AS share_of_churn_charges_percent

FROM revenue_summary

ORDER BY churn_monthly_charges DESC;

-- QUERY 8: Data quality and financial reconciliation

WITH contract_totals AS (
    SELECT
        Contract,
        COUNT(*) AS customer_count,
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
            AS churn_count,
        SUM(MonthlyCharges) AS monthly_charges,
        SUM(
            CASE WHEN Churn = 'Yes'
                THEN MonthlyCharges ELSE 0 END
        ) AS churn_monthly_charges
    FROM customers
    GROUP BY Contract
),

reconciliation AS (
    SELECT
        SUM(customer_count) AS segment_customers,
        SUM(churn_count) AS segment_churn,
        SUM(monthly_charges) AS segment_charges,
        SUM(churn_monthly_charges) AS segment_churn_charges
    FROM contract_totals
)

SELECT
    (SELECT COUNT(*) FROM customers) AS source_customers,
    segment_customers,

    (SELECT COUNT(DISTINCT customerID) FROM customers)
        AS unique_customer_ids,

    (SELECT COUNT(*) FROM customers WHERE TotalCharges IS NULL)
        AS missing_total_charges,

    (SELECT SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
     FROM customers) AS source_churn,

    segment_churn,

    ROUND(
        (SELECT SUM(MonthlyCharges) FROM customers)
        - segment_charges,
        2
    ) AS monthly_charges_difference,

    ROUND(
        (SELECT SUM(
            CASE WHEN Churn = 'Yes'
                THEN MonthlyCharges ELSE 0 END
        ) FROM customers)
        - segment_churn_charges,
        2
    ) AS churn_charges_difference

FROM reconciliation;