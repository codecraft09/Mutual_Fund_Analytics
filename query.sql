-- 1. Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV per month
SELECT strftime('%Y-%m', date) AS month,
       AVG(nav) AS average_nav
FROM nav_history
GROUP BY month
ORDER BY month;

-- 3. SIP year-over-year growth
SELECT
    strftime('%Y', transaction_date) AS year,
    SUM(amount_inr) AS sip_amount
FROM investor_transactions
WHERE UPPER(transaction_type) = 'SIP'
GROUP BY year
ORDER BY year;

-- 4. Transactions by state
SELECT state, COUNT(*) AS total_transactions
FROM investor_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- 5. Funds with expense ratio below 1%
SELECT scheme_name, expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1;

-- 6. Top 5 funds by 1-year return
SELECT scheme_name, return_1yr_pct
FROM scheme_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 7. Top 5 funds by 3-year return
SELECT scheme_name, return_3yr_pct
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;

-- 8. Transaction amount by transaction type
SELECT transaction_type, SUM(amount_inr) AS total_amount
FROM investor_transactions
GROUP BY transaction_type;

-- 9. Average expense ratio by category
SELECT category, AVG(expense_ratio_pct) AS average_expense_ratio
FROM scheme_performance
GROUP BY category;

-- 10. Total investment by payment mode
SELECT payment_mode, SUM(amount_inr) AS total_investment
FROM investor_transactions
GROUP BY payment_mode;