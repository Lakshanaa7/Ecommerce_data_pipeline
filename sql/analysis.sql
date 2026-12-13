
-- 1. Display all cleaned sales records
SELECT *
FROM sales;


-- 2. Calculate total revenue
SELECT
    SUM(total_sales) AS total_revenue
FROM sales;


-- 3. Find total number of orders
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM sales;


-- 4. Find the best-selling products by quantity
SELECT
    product,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC;


-- 5. Calculate revenue by product
SELECT
    product,
    SUM(total_sales) AS product_revenue
FROM sales
GROUP BY product
ORDER BY product_revenue DESC;


-- 6. Calculate daily revenue
SELECT
    DATE(order_date) AS order_day,
    SUM(total_sales) AS daily_revenue
FROM sales
GROUP BY DATE(order_date)
ORDER BY order_day;
