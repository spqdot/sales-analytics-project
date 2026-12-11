-- 1. Total revenue by product
SELECT
    Product,
    SUM(TotalSales) AS Revenue
FROM FactSales
GROUP BY Product
ORDER BY Revenue DESC;

-- 2. Total revenue by customer
SELECT
    Customer,
    SUM(TotalSales) AS Revenue
FROM FactSales
GROUP BY Customer
ORDER BY Revenue DESC;

-- 3. Daily sales
SELECT
    OrderDate,
    SUM(TotalSales) AS DailyRevenue
FROM FactSales
GROUP BY OrderDate
ORDER BY OrderDate;