SELECT category, SUM(total_sales) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;
SELECT city, SUM(total_sales) AS total_revenue
FROM sales
GROUP BY city
ORDER BY total_revenue DESC;
SELECT product, SUM(quantity) AS units_sold
FROM sales
GROUP BY product
ORDER BY units_sold DESC;