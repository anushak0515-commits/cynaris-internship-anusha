
-- ==========================================
-- CYNARIS INTERNSHIP
-- WEEK 1 - DAY 2
-- SQL JOINS - COMBINING TABLES
-- ==========================================

-- 1. INNER JOIN
-- Find customers who have placed orders

SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.amount
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id;


-- 2. LEFT JOIN
-- Display all customers including those without orders

SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.amount
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id;


-- 3. RIGHT JOIN
-- Display all orders including unmatched customers

SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.customer_id,
    o.amount
FROM customers c
RIGHT JOIN orders o
ON c.customer_id = o.customer_id;


-- 4. FULL OUTER JOIN
-- Display all customers and all orders

SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.customer_id,
    o.amount
FROM customers c
FULL OUTER JOIN orders o
ON c.customer_id = o.customer_id;


-- 5. TABLE ALIASES
-- Use short names for readable queries

SELECT
    c.customer_name,
    o.order_id,
    o.amount
FROM customers AS c
INNER JOIN orders AS o
ON c.customer_id = o.customer_id;


-- 6. DUPLICATE ROW ANALYSIS
-- Count orders for each customer

SELECT
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;


-- 7. SELF JOIN
-- Find employees and their managers

SELECT
    e.employee_name AS employee,
    m.employee_name AS manager
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.employee_id;
