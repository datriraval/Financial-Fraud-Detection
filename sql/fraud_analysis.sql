
-- 1. Total number of transactions
SELECT COUNT(*) AS total_transactions
FROM public.transactions;

-- 2. Fraud versus legitimate transactions
SELECT
    actual_class,
    COUNT(*) AS transaction_count
FROM public.transactions
GROUP BY actual_class
ORDER BY actual_class;

-- 3. Transaction amount analysis
SELECT
    actual_class,
    COUNT(*) AS total_transactions,
    ROUND(AVG(amount), 2) AS average_amount,
    ROUND(MIN(amount), 2) AS minimum_amount,
    ROUND(MAX(amount), 2) AS maximum_amount,
    ROUND(SUM(amount), 2) AS total_amount
FROM public.transactions
GROUP BY actual_class
ORDER BY actual_class;
