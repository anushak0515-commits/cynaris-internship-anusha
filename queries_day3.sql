
-- ==========================================
-- CYNARIS INTERNSHIP
-- WEEK 1 - DAY 3
-- SQL AGGREGATIONS
-- ==========================================

-- 1. COUNT: Total sales records

SELECT COUNT(*) AS total_sales
FROM sales;


-- 2. SUM: Total revenue

SELECT SUM(amount) AS total_revenue
FROM sales;


-- 3. AVG: Average sales amount

SELECT AVG(amount) AS average_sales
FROM sales;


-- 4. MAX: Highest sale

SELECT MAX(amount) AS highest_sale
FROM sales;


-- 5. MIN: Lowest sale

SELECT MIN(amount) AS lowest_sale
FROM sales;


-- 6. GROUP BY REGION

SELECT
    region,
    COUNT(*) AS total_sales,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY region;


-- 7. GROUP BY PRODUCT

SELECT
    product,
    SUM(amount) AS total_revenue,
    AVG(amount) AS average_sales
FROM sales
GROUP BY product;


-- 8. GROUP BY MONTH

SELECT
    strftime('%Y-%m', sale_date) AS sales_month,
    COUNT(*) AS total_sales,
    SUM(amount) AS monthly_revenue
FROM sales
GROUP BY strftime('%Y-%m', sale_date)
ORDER BY sales_month;


-- 9. HAVING

SELECT
    region,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY region
HAVING SUM(amount) > 130000;


-- 10. WINDOW FUNCTION

SELECT
    id,
    product,
    sale_date,
    amount,
    SUM(amount) OVER (
        ORDER BY sale_date, id
    ) AS running_total
FROM sales;
