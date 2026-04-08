-- 1. Last booked room per user
SELECT user_id, room_no 
FROM bookings 
WHERE (user_id, booking_date) IN (SELECT user_id, MAX(booking_date) FROM bookings GROUP BY user_id);

-- 2. Nov 2021 Revenue
SELECT b.booking_id, SUM(i.item_rate * bc.item_quantity) as total_billing
FROM bookings b
JOIN booking_commercials bc ON b.booking_id = bc.booking_id
JOIN items i ON bc.item_id = i.item_id
WHERE b.booking_date BETWEEN '2021-11-01' AND '2021-11-30'
GROUP BY b.booking_id;

-- 5. 2nd Highest Bill of each month
WITH MonthlyBills AS (
    SELECT bill_id, MONTH(bill_date) as mth, SUM(item_quantity * 100) as val -- Simplified rate
    FROM booking_commercials GROUP BY bill_id, mth
),
RankedBills AS (
    SELECT *, DENSE_RANK() OVER(PARTITION BY mth ORDER BY val DESC) as rnk FROM MonthlyBills
)
SELECT * FROM RankedBills WHERE rnk = 2;