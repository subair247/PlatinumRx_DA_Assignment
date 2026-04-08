-- 1. Revenue by sales channel for a given year (e.g., 2021) [cite: 54]
SELECT sales_channel, SUM(amount) AS total_revenue
FROM clinic_sales
WHERE YEAR(datetime) = 2021
GROUP BY sales_channel;

-- 2. Top 10 most valuable customers [cite: 55]
SELECT uid, SUM(amount) AS total_spent
FROM clinic_sales
WHERE YEAR(datetime) = 2021
GROUP BY uid
ORDER BY total_spent DESC
LIMIT 10;

-- 3. Month-wise Profitability Status [cite: 56]
SELECT 
    MONTH(s.datetime) AS month_num,
    SUM(s.amount) AS revenue,
    COALESCE(e.total_expenses, 0) AS expenses,
    (SUM(s.amount) - COALESCE(e.total_expenses, 0)) AS profit,
    CASE 
        WHEN (SUM(s.amount) - COALESCE(e.total_expenses, 0)) > 0 THEN 'Profitable' 
        ELSE 'Not-Profitable' 
    END AS status
FROM clinic_sales s
LEFT JOIN (
    SELECT MONTH(datetime) as m, SUM(amount) as total_expenses 
    FROM expenses GROUP BY m
) e ON MONTH(s.datetime) = e.m
GROUP BY MONTH(s.datetime);