# Credit Card Portfolio Risk & Customer Segmentation Pipeline

An end-to-end financial analytics pipeline built with **Python (`pandas`, `numpy`, `pymysql`)** and **MySQL** to clean, structure, and segment **8,950 retail credit card accounts** ($40.22M total credit extended) by default exposure, credit utilization, and revenue contribution.

---

## Executive Summary & Key Findings

Evaluating portfolio health through aggregate averages masks concentrated default risk. Segmenting all 8,950 cardholders across utilization ratios, repayment behavior, and cash-advance dependency revealed three critical dynamics:

- **Concentrated Default Exposure:** **Over-Limit** (`227` accounts, `115.06%` avg utilization) and **Near-Maxed High Risk** (`1,817` accounts, `88.76%` avg utilization) represent just **22.84%** of cardholders, yet carry **$5.92M (`42.3%`)** of the bank's **$14.00M** total unpaid balance.
- **Liquidity Distress Signals:** **Cash-Advance Dependent** borrowers (`2,233` accounts, `24.95%`) withdrew **$6.05M (`69.1%`)** of all cash advances across the portfolio while generating only **$669K** in retail purchase volume.
- **Core Sustainable Revenue Engine:** **Healthy Revolvers** (`3,794` accounts, `42.39%`) maintain a disciplined **18.25%** average utilization while driving **$5.29M (`58.9%`)** of total retail purchases and carrying **$3.41M** in interest-generating balances.

---

## Portfolio Segmentation Breakdown

| Customer Segment | Accounts | Share | Total Balance | Avg Utilization | Retail Purchases | Cash Advances |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Over-Limit (>100% Util)** | 227 | 2.54% | $511,424.55 | 115.06% | $239,629.43 | $91,306.73 |
| **Near-Maxed High Risk (75–100%)** | 1,817 | 20.30% | $5,413,149.36 | 88.76% | $1,007,343.51 | $2,194,814.62 |
| **Cash-Advance Dependent** | 2,233 | 24.95% | $4,503,417.55 | 39.34% | $669,194.91 | $6,053,452.20 |
| **Prime Transactors** | 804 | 8.98% | $166,848.52 | 4.46% | $1,750,134.02 | $21,858.95 |
| **Healthy Revolvers** | 3,794 | 42.39% | $3,407,379.48 | 18.25% | $5,290,856.02 | $399,359.93 |
| **Low-Activity / Dormant** | 75 | 0.84% | $30.23 | 0.00% | $21,525.37 | $103.93 |

![Outstanding Debt Exposure by Customer Segment](images/debt_exposure_by_segment.png)

![Retail Purchases vs Cash Advances](images/purchases_vs_cash_advances.png)

---

## Architecture & Methodology

1. **Automated Python ETL (`clean_credit_data.py`):**
   - Standardized all 18 schema headers to lowercase `snake_case` and enforced `cust_id` primary-key uniqueness.
   - Imputed missing `credit_limit` and `minimum_payments` records using **median imputation** rather than mean imputation to prevent ultra-high-balance outliers from skewing risk thresholds.
2. **Relational Database Design (`schema.sql`):**
   - Modeled `portfolio_finance.credit_transactions` in MySQL using exact `DECIMAL(12,2)` precision for monetary balances and `DECIMAL(5,4)` for behavioral frequency ratios.
3. **Financial & Risk SQL Analytics (`analysis.sql`):**
   - Built multi-tier `CASE WHEN` behavioral classification rules and an early-warning default watchlist isolating accounts above 90% utilization with >$1,000 in cash advances and zero full-payment cycles.

---

## Strategic Credit-Policy Recommendations

- **Automated Credit-Line Freezes:** Immediately suspend automatic credit-limit increases on the **2,044 Over-Limit and Near-Maxed accounts** ($5.92M balance exposure) and cap daily cash-advance limits for accounts exceeding 75% utilization.
- **Early-Intervention Restructuring:** Offer structured installment conversion plans to top watchlist accounts (e.g., `C11047` at `112.5%` utilization and `$10,249.92` in cash advances) before delinquency progresses to charge-off.
- **Revolver Retention & Transactor Upsell:** Target **Healthy Revolvers** (`3,794` accounts, `18.25%` utilization) with selective limit increases and merchant-category cashback to expand safe interest and interchange yield.