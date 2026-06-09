-- analysis.sql
-- Business questions answered against the cleaned `orders` table in ecommerce.db.
-- Run with: sqlite3 data/ecommerce.db < sql/analysis.sql

-- 1. Headline numbers: total revenue, orders, average order value
SELECT
    ROUND(SUM(revenue), 2)          AS total_revenue,
    COUNT(*)                        AS total_orders,
    ROUND(AVG(revenue), 2)          AS avg_order_value
FROM orders;

-- 2. Revenue by product category (what drives the business)
SELECT
    category,
    ROUND(SUM(revenue), 2)          AS revenue,
    COUNT(*)                        AS orders,
    ROUND(AVG(revenue), 2)          AS avg_order_value
FROM orders
GROUP BY category
ORDER BY revenue DESC;

-- 3. Monthly revenue trend with month-over-month growth (window function)
SELECT
    order_month,
    ROUND(SUM(revenue), 2)          AS revenue,
    ROUND(
        100.0 * (SUM(revenue) - LAG(SUM(revenue)) OVER (ORDER BY order_month))
        / LAG(SUM(revenue)) OVER (ORDER BY order_month), 1
    )                               AS mom_growth_pct
FROM orders
GROUP BY order_month
ORDER BY order_month;

-- 4. Top 10 customers by lifetime spend
SELECT
    customer_id,
    ROUND(SUM(revenue), 2)          AS lifetime_value,
    COUNT(*)                        AS orders
FROM orders
GROUP BY customer_id
ORDER BY lifetime_value DESC
LIMIT 10;

-- 5. Channel performance by region (cross-tab style)
SELECT
    region,
    channel,
    ROUND(SUM(revenue), 2)          AS revenue
FROM orders
GROUP BY region, channel
ORDER BY region, revenue DESC;
