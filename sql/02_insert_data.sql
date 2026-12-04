
-- =====================================================
-- MILANO STORE ANALYTICS
-- File: 02_insert_data.sql
-- Description: Insert data into all project tables
-- =====================================================

BEGIN;

-- 1. CUSTOMERS (8 records)
INSERT INTO customers
(customer_id, name, email, city, created_at)
OVERRIDING SYSTEM VALUE
VALUES
(1, 'Marco Rossi', 'marco.rossi@example.com', 'Milano', '2025-01-10'),
(2, 'Giulia Bianchi', 'giulia.bianchi@example.com', 'Roma', '2025-01-15'),
(3, 'Luca Ferrari', 'luca.ferrari@example.com', 'Milano', '2025-02-02'),
(4, 'Sofia Romano', 'sofia.romano@example.com', 'Torino', '2025-02-18'),
(5, 'Alessandro Conti', 'alessandro.conti@example.com', 'Bologna', '2025-03-05'),
(6, 'Chiara Ricci', 'chiara.ricci@example.com', 'Milano', '2025-03-11'),
(7, 'Matteo Marino', 'matteo.marino@example.com', 'Firenze', '2025-04-01'),
(8, 'Elena Greco', 'elena.greco@example.com', 'Roma', '2025-05-03');


-- 2. PRODUCTS (10 records)
INSERT INTO products
(product_id, product_name, category, price, stock)
OVERRIDING SYSTEM VALUE
VALUES
(1, 'Laptop Pro 14', 'Electronics', 1299.99, 12),
(2, 'Wireless Mouse', 'Electronics', 24.90, 80),
(3, 'Mechanical Keyboard', 'Electronics', 79.90, 35),
(4, 'USB-C Hub', 'Accessories', 45.00, 40),
(5, 'Desk Chair', 'Furniture', 189.99, 15),
(6, 'Standing Desk', 'Furniture', 349.00, 8),
(7, 'Notebook A5', 'Stationery', 4.50, 200),
(8, 'Desk Lamp', 'Accessories', 32.50, 25),
(9, 'Monitor 27', 'Electronics', 299.90, 18),
(10, 'Office Backpack', 'Accessories', 59.90, 30);


-- 3. ORDERS (12 records)
INSERT INTO orders
(order_id, customer_id, order_date, status)
OVERRIDING SYSTEM VALUE
VALUES
(1, 1, '2025-05-02', 'completed'),
(2, 2, '2025-05-04', 'completed'),
(3, 3, '2025-05-08', 'completed'),
(4, 1, '2025-05-12', 'completed'),
(5, 4, '2025-05-15', 'pending'),
(6, 5, '2025-06-01', 'completed'),
(7, 6, '2025-06-05', 'completed'),
(8, 2, '2025-06-10', 'cancelled'),
(9, 7, '2025-06-14', 'completed'),
(10, 8, '2025-06-20', 'pending'),
(11, 3, '2025-07-03', 'completed'),
(12, 6, '2025-07-09', 'completed');


-- 4. ORDER_ITEMS (21 records)
INSERT INTO order_items
(order_item_id, order_id, product_id, quantity, unit_price)
OVERRIDING SYSTEM VALUE
VALUES
(1, 1, 1, 1, 1299.99),
(2, 1, 2, 2, 24.90),
(3, 2, 3, 1, 79.90),
(4, 2, 7, 5, 4.50),
(5, 3, 5, 1, 189.99),
(6, 3, 8, 2, 32.50),
(7, 4, 9, 1, 299.90),
(8, 4, 4, 1, 45.00),
(9, 5, 6, 1, 349.00),
(10, 6, 1, 1, 1299.99),
(11, 6, 10, 1, 59.90),
(12, 7, 2, 3, 24.90),
(13, 7, 3, 1, 79.90),
(14, 8, 7, 10, 4.50),
(15, 9, 5, 2, 189.99),
(16, 9, 8, 1, 32.50),
(17, 10, 10, 1, 59.90),
(18, 11, 9, 2, 299.90),
(19, 11, 4, 2, 45.00),
(20, 12, 6, 1, 349.00),
(21, 12, 2, 2, 24.90);


-- 5. PAYMENTS (12 records)
INSERT INTO payments
(payment_id, order_id, payment_date, amount, payment_method, payment_status)
OVERRIDING SYSTEM VALUE
VALUES
(1, 1, '2025-05-02', 1349.79, 'card', 'completed'),
(2, 2, '2025-05-04', 102.40, 'paypal', 'completed'),
(3, 3, '2025-05-08', 254.99, 'card', 'completed'),
(4, 4, '2025-05-12', 344.90, 'card', 'completed'),
(5, 5, NULL, 349.00, 'card', 'pending'),
(6, 6, '2025-06-01', 1359.89, 'bank_transfer', 'completed'),
(7, 7, '2025-06-05', 154.60, 'card', 'completed'),
(8, 8, NULL, 45.00, 'paypal', 'failed'),
(9, 9, '2025-07-03', 412.48, 'pending', 'completed'),
(10, 10, NULL, 59.90, 'card', 'pending'),
(11, 11, '2025-07-03', 689.80, 'paypal', 'completed'),
(12, 12, '2025-07-09', 398.80, 'card', 'completed');


-- Update identity sequences after inserting explicit IDs
SELECT setval(pg_get_serial_sequence('customers', 'customer_id'), (SELECT MAX(customer_id) FROM customers));
SELECT setval(pg_get_serial_sequence('products', 'product_id'), (SELECT MAX(product_id) FROM products));
SELECT setval(pg_get_serial_sequence('orders', 'order_id'), (SELECT MAX(order_id) FROM orders));
SELECT setval(pg_get_serial_sequence('order_items', 'order_item_id'), (SELECT MAX(order_item_id) FROM order_items));
SELECT setval(pg_get_serial_sequence('payments', 'payment_id'), (SELECT MAX(payment_id) FROM payments));

COMMIT;

-- End of file
