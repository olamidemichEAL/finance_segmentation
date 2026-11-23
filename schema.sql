CREATE DATABASE IF NOT EXISTS portfolio_finance;
USE portfolio_finance;

CREATE TABLE credit_transactions (
    cust_id VARCHAR(50) PRIMARY KEY,
    balance DECIMAL(12,2),
    balance_frequency DECIMAL(5,4),
    purchases DECIMAL(12,2),
    oneoff_purchases DECIMAL(12,2),
    installments_purchases DECIMAL(12,2),
    cash_advance DECIMAL(12,2),
    purchases_frequency DECIMAL(5,4),
    oneoff_purchases_frequency DECIMAL(5,4),
    purchases_installments_frequency DECIMAL(5,4),
    cash_advance_frequency DECIMAL(5,4),
    cash_advance_trx INT,
    purchases_trx INT,
    credit_limit DECIMAL(12,2),
    payments DECIMAL(12,2),
    minimum_payments DECIMAL(12,2),
    prcfullpayment DECIMAL(5,4),
    tenure INT
);