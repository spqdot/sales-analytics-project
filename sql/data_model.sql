
-- Customer dimension table
CREATE OR REPLACE TABLE DimCustomer AS
SELECT DISTINCT
    Customer
FROM FactSales;

-- Product dimension table
CREATE OR REPLACE TABLE DimProduct AS
SELECT DISTINCT
    Product,
    Price
FROM FactSales;

-- Central fact table
CREATE OR REPLACE TABLE FactSalesModel AS
SELECT
    OrderID,
    Customer,
    Product,
    OrderDate,
    Quantity,
    Price,
    TotalSales
FROM FactSales;
