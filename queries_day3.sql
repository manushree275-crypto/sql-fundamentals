
USE business_intelligence;
SELECT DATABASE();

SELECT DATABASE();
CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    sale_date DATE,
    region VARCHAR(50),
    category VARCHAR(50),
    product VARCHAR(100),
    quantity INT,
    sales_amount DECIMAL(10,2)
);
SHOW TABLES;
INSERT INTO sales
(sale_id, sale_date, region, category, product, quantity, sales_amount)
VALUES
(1, '2026-12-01', 'South', 'Electronics', 'Laptop', 2, 100000),
(2, '2026-12-02', 'North', 'Clothing', 'Shirt', 5, 5000),
(3, '2026-12-03', 'South', 'Furniture', 'Chair', 3, 9000),
(4, '2026-12-04', 'East', 'Electronics', 'Mobile', 4, 80000),
(5, '2026-12-05', 'West', 'Clothing', 'Jeans', 2, 4000),
(6, '2026-12-06', 'South', 'Electronics', 'Headphones', 5, 10000),
(7, '2026-12-07', 'North', 'Furniture', 'Table', 2, 12000),
(8, '2026-12-08', 'East', 'Clothing', 'Shoes', 3, 6000),
(9, '2026-12-09', 'West', 'Electronics', 'Tablet', 2, 30000),
(10, '2026-12-10', 'South', 'Clothing', 'Dress', 4, 8000),
(11, '2026-12-11', 'North', 'Electronics', 'Monitor', 2, 20000),
(12, '2026-12-12', 'West', 'Furniture', 'Sofa', 1, 25000);

SELECT * FROM sales;
SELECT COUNT(*) AS total_orders
FROM sales;

SELECT SUM(sales_amount) AS total_revenue
FROM sales;

SELECT AVG(sales_amount) AS average_sales
FROM sales;

SELECT MAX(sales_amount) AS highest_sale
FROM sales;

SELECT MIN(sales_amount) AS lowest_sale
FROM sales;

SELECT
    region,
    SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region;

SELECT
    category,
    SUM(sales_amount) AS total_sales
FROM sales
GROUP BY category;

SELECT
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    SUM(sales_amount) AS monthly_sales
FROM sales
GROUP BY DATE_FORMAT(sale_date, '%Y-%m');

SELECT
    region,
    SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region
HAVING SUM(sales_amount) > 50000;

SELECT
    sale_id,
    region,
    sales_amount,
    SUM(sales_amount) OVER() AS total_revenue
FROM sales;

