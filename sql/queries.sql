SELECT SUM(Sales)
FROM sales_data;

SELECT Region, SUM(Sales)
FROM sales_data
GROUP BY Region;

SELECT "Customer Name", SUM(Sales) AS Total
FROM sales_data
GROUP BY "Customer Name"
ORDER BY Total DESC
LIMIT 10;

SELECT * FROM sales_data LIMIT 5;

SELECT SUM(Sales) AS Total_Sales
FROM sales_data;

SELECT Region, SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Region;