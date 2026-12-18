SELECT
    id,
    product,
    region,
    amount
FROM sales
WHERE amount > (
    SELECT AVG(amount)
    FROM sales
);

SELECT
    s.id,
    s.product,
    s.region,
    s.amount
FROM sales s
WHERE s.amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s.region
)
ORDER BY s.region;


WITH average_sales AS (
    SELECT AVG(amount) AS avg_amount
    FROM sales
)

SELECT
    id,
    product,
    region,
    amount
FROM sales
WHERE amount > (
    SELECT avg_amount
    FROM average_sales
);

WITH regional_sales AS (
    SELECT
        region,
        SUM(amount) AS total_revenue
    FROM sales
    GROUP BY region
),

average_region_revenue AS (
    SELECT AVG(total_revenue) AS avg_revenue
    FROM regional_sales
)

SELECT
    region,
    total_revenue
FROM regional_sales
WHERE total_revenue > (
    SELECT avg_revenue
    FROM average_region_revenue
)
ORDER BY total_revenue DESC;
