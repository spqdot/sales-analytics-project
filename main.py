
import duckdb
from src.transform import load_and_transform_data

# Load and transform sales data
df = load_and_transform_data("data/sales.csv")

print("Transformed Sales Data:")
print(df)

# Connect to DuckDB database
con = duckdb.connect("sales_analytics.db")

# Create a table from the transformed DataFrame
con.register("sales_df", df)

con.execute("""
    CREATE OR REPLACE TABLE FactSales AS
    SELECT * FROM sales_df
""")

print("\nData successfully loaded into DuckDB!")

# Calculate total revenue
result = con.execute("""
    SELECT SUM(TotalSales) AS TotalRevenue
    FROM FactSales
""").fetchdf()

print("\nTotal Revenue:")
print(result)

# Sales analysis by product
product_sales = con.execute("""
    SELECT
        Product,
        SUM(TotalSales) AS Revenue
    FROM FactSales
    GROUP BY Product
    ORDER BY Revenue DESC
""").fetchdf()

print("\nRevenue by Product:")
print(product_sales)

# Sales analysis by customer
customer_sales = con.execute("""
    SELECT
        Customer,
        SUM(TotalSales) AS Revenue
    FROM FactSales
    GROUP BY Customer
    ORDER BY Revenue DESC
""").fetchdf()

print("\nRevenue by Customer:")
print(customer_sales)

# Create Customer Dimension
con.execute("""
    CREATE OR REPLACE TABLE DimCustomer AS
    SELECT
        ROW_NUMBER() OVER (ORDER BY Customer) AS CustomerID,
        Customer
    FROM (
        SELECT DISTINCT Customer
        FROM FactSales
    )
""")

# Create Product Dimension
con.execute("""
    CREATE OR REPLACE TABLE DimProduct AS
    SELECT
        ROW_NUMBER() OVER (ORDER BY Product) AS ProductID,
        Product,
        Price
    FROM (
        SELECT DISTINCT Product, Price
        FROM FactSales
    )
""")

# Create Fact table with foreign keys
con.execute("""
    CREATE OR REPLACE TABLE FactSalesModel AS
    SELECT
        s.OrderID,
        c.CustomerID,
        p.ProductID,
        s.OrderDate,
        s.Quantity,
        s.TotalSales
    FROM FactSales s
    JOIN DimCustomer c
        ON s.Customer = c.Customer
    JOIN DimProduct p
        ON s.Product = p.Product
""")

print("\nStar Schema Created!")

print(con.execute("""
    SELECT *
    FROM FactSalesModel
""").fetchdf())

print("\nData Model Created Successfully!")

print("\nCustomer Dimension:")
print(con.execute("SELECT * FROM DimCustomer").fetchdf())

print("\nProduct Dimension:")
print(con.execute("SELECT * FROM DimProduct").fetchdf())

print("\nSales Report Using Star Schema:")

print(con.execute("""
    SELECT
        c.Customer,
        p.Product,
        f.Quantity,
        f.TotalSales
    FROM FactSalesModel f
    JOIN DimCustomer c
        ON f.CustomerID = c.CustomerID
    JOIN DimProduct p
        ON f.ProductID = p.ProductID
    ORDER BY f.TotalSales DESC
""").fetchdf())
con.close()
