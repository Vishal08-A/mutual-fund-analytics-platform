-- 1. Top 10 funds by 1-year return
SELECT f.scheme_name, p.return_1yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 10;


-- 2. Top 10 funds by 3-year return
SELECT f.scheme_name, p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 3. Average NAV by scheme
SELECT f.scheme_name, ROUND(AVG(n.nav), 4) AS average_nav
FROM fact_nav n
JOIN dim_fund f ON n.amfi_code = f.amfi_code
GROUP BY f.amfi_code, f.scheme_name
ORDER BY average_nav DESC;


-- 4. Latest AUM by fund house
SELECT fund_house, aum_crore, num_schemes
FROM fact_aum
WHERE date = (SELECT MAX(date) FROM fact_aum)
ORDER BY aum_crore DESC;


-- 5. Total SIP investment
SELECT COUNT(*) AS sip_transactions,
       SUM(amount_inr) AS total_sip_amount
FROM fact_transactions
WHERE UPPER(transaction_type) = 'SIP';


-- 6. Total redemption amount
SELECT COUNT(*) AS redemption_transactions,
       SUM(amount_inr) AS total_redemption_amount
FROM fact_transactions
WHERE UPPER(transaction_type) = 'REDEMPTION';


-- 7. Transactions by city
SELECT city, COUNT(*) AS transaction_count,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY city
ORDER BY total_amount DESC
LIMIT 10;


-- 8. Average Sharpe ratio by category
SELECT f.category, ROUND(AVG(p.sharpe_ratio), 3) AS avg_sharpe
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
GROUP BY f.category
ORDER BY avg_sharpe DESC;


-- 9. Funds with the lowest expense ratio
SELECT scheme_name, expense_ratio_pct
FROM dim_fund
ORDER BY expense_ratio_pct ASC
LIMIT 10;


-- 10. Monthly transaction trends
SELECT substr(transaction_date, 1, 7) AS transaction_month,
       COUNT(*) AS transaction_count,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_month
ORDER BY transaction_month;