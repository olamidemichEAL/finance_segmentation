USE portfolio_finance;

-- 1. Portfolio Exposure & Liquidity Baseline
SELECT 
    COUNT(*) AS total_accounts,
    ROUND(SUM(credit_limit), 2) AS total_credit_extended,
    ROUND(SUM(balance), 2) AS total_outstanding_balance,
    ROUND(AVG(balance / NULLIF(credit_limit, 0)) * 100, 2) AS avg_utilization_pct,
    ROUND(SUM(purchases), 2) AS total_purchase_volume,
    ROUND(SUM(cash_advance), 2) AS total_cash_advance_volume
FROM credit_transactions;

-- 2. Customer Revenue & Risk Segmentation (Scaled from C10003, C10006, C10011 & C10015)
SELECT 
    CASE 
        WHEN (balance / NULLIF(credit_limit, 0)) > 1.00 THEN '1. Over-Limit (>100% Util)'
        WHEN (balance / NULLIF(credit_limit, 0)) >= 0.75 AND prcfullpayment < 0.10 THEN '2. Near-Maxed High Risk (75-100%)'
        WHEN cash_advance > purchases AND cash_advance > 0 THEN '3. Cash-Advance Dependent'
        WHEN prcfullpayment >= 0.75 AND purchases > 0 THEN '4. Prime Transactors'
        WHEN balance > 0 AND prcfullpayment < 0.75 THEN '5. Healthy Revolvers'
        ELSE '6. Low-Activity / Dormant'
    END AS customer_segment,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM credit_transactions), 2) AS pct_of_portfolio,
    ROUND(SUM(balance), 2) AS total_outstanding_balance,
    ROUND(AVG(balance / NULLIF(credit_limit, 0)) * 100, 2) AS avg_utilization_pct,
    ROUND(SUM(purchases), 2) AS segment_purchases,
    ROUND(SUM(cash_advance), 2) AS segment_cash_advances
FROM credit_transactions
GROUP BY customer_segment
ORDER BY customer_segment ASC;

-- 3. Default Early-Warning Watchlist (Over-Limit + Heavy Cash Advance + Zero Full Payments)
SELECT 
    cust_id,
    balance,
    credit_limit,
    ROUND((balance / NULLIF(credit_limit, 0)) * 100, 1) AS utilization_pct,
    cash_advance,
    purchases,
    minimum_payments,
    prcfullpayment
FROM credit_transactions
WHERE (balance / NULLIF(credit_limit, 0)) > 0.90
  AND cash_advance > 1000
  AND prcfullpayment = 0
ORDER BY balance DESC
LIMIT 10;