SELECT
    o.status AS order_status,
    p.payment_status,
    COUNT(*) AS total
FROM orders o
JOIN payments p
    ON o.order_id = p.order_id
GROUP BY
    o.status,
    p.payment_status
ORDER BY
    o.status;
