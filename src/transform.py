
import pandas as pd

def load_and_transform_data(file_path):
    # Load CSV data
    df = pd.read_csv(file_path)

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["OrderID"])

    # Convert OrderDate to datetime
    df["OrderDate"] = pd.to_datetime(df["OrderDate"])

    # Calculate total sales
    df["TotalSales"] = df["Price"] * df["Quantity"]

    # Return transformed data
    return df
