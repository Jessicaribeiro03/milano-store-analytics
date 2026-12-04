SELECT
    COUNT(DISTINCT order_id) AS completed_orders,
    SUM(amount) AS total_revenue,
    ROUND(
        SUM(amount) / COUNT(DISTINCT order_id),
        2
    ) AS average_order_value
FROM payments
WHERE payment_status = 'completed';
