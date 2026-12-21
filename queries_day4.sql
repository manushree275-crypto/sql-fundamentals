USE business_intelligence;
SELECT DATABASE();
SELECT * FROM sales;
-- Non-correlated Subquery
SELECT sale_id, region, product, sales_amount
FROM sales
WHERE sales_amount > (
    SELECT AVG(sales_amount)
    FROM sales
);

-- Correlated Subquery
SELECT sale_id, region, product, sales_amount
FROM sales s1
WHERE sales_amount = (
    SELECT MAX(sales_amount)
    FROM sales s2
    WHERE s2.region = s1.region
);
WITH average_sales AS (
    SELECT AVG(sales_amount) AS avg_amount
    FROM sales
)
SELECT sale_id, region, product, sales_amount
FROM sales
WHERE sales_amount > (
    SELECT avg_amount
    FROM average_sales
);

-- Chain Two  CTEs in one Query
WITH region_sales AS (
    SELECT region, SUM(sales_amount) AS total_sales
    FROM sales
    GROUP BY region
),
high_sales AS (
    SELECT region, total_sales
    FROM region_sales
    WHERE total_sales > 50000
)
SELECT *
FROM high_sales;
