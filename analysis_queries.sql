-- 1. Total Revenue by Category (Aggregate + Group By)
SELECT 
    category, 
    SUM(total_amount) as total_revenue,
    COUNT(order_id) as number_of_orders
FROM sales
GROUP BY category;

-- 2. High-Value Orders (WHERE + Order By)
SELECT 
    order_id, 
    product_name, 
    total_amount, 
    order_date
FROM sales
WHERE total_amount > 500
ORDER BY total_amount DESC;

-- 3. Monthly Sales Summary
SELECT 
    strftime('%Y-%m', order_date) as sales_month,
    SUM(total_amount) as monthly_revenue
FROM sales
GROUP BY sales_month;

-- 4. Customer Purchasing Behavior (Subquery / CTE)
-- Returns customers who have placed more than one order
SELECT customer_id, order_count
FROM (
    SELECT customer_id, COUNT(order_id) as order_count
    FROM sales
    GROUP BY customer_id
) behavior
WHERE order_count > 1;
