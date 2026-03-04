"""
Task 1: Sales Analytics with NumPy & Pandas
============================================

You work at a small online store. You have raw sales data as a list of dictionaries.
Your goal: analyze it using NumPy and Pandas.

Requirements:
    1. Create a DataFrame from the provided raw data.
    2. Add a new column "total" = price * quantity.
    3. Find the product with the highest total revenue.
    4. Calculate the average revenue per category using groupby.
    5. Find all orders where quantity > 2 and price > 50.
    6. Using NumPy, calculate the standard deviation of the "total" column.

Expected output (approximate):
    - DataFrame with "total" column
    - Best product by revenue: "Laptop"
    - Average revenue per category: Electronics=..., Clothing=..., Books=...
    - Filtered orders (quantity > 2 and price > 50)
    - Standard deviation of totals
"""

import numpy as np
import pandas as pd


RAW_DATA = [
    {"product": "Laptop",     "category": "Electronics", "price": 999.99, "quantity": 3},
    {"product": "Mouse",      "category": "Electronics", "price": 29.99,  "quantity": 10},
    {"product": "T-Shirt",    "category": "Clothing",    "price": 19.99,  "quantity": 5},
    {"product": "Jeans",      "category": "Clothing",    "price": 59.99,  "quantity": 4},
    {"product": "Python Book","category": "Books",        "price": 39.99,  "quantity": 7},
    {"product": "Keyboard",   "category": "Electronics", "price": 79.99,  "quantity": 2},
    {"product": "Hoodie",     "category": "Clothing",    "price": 45.00,  "quantity": 3},
    {"product": "Data Book",  "category": "Books",        "price": 54.99,  "quantity": 1},
]


def create_sales_dataframe(data: list[dict]) -> pd.DataFrame:

    df = pd.DataFrame(data)


    df['total'] = df['price'] * df['quantity']
    return df

def best_product_by_revenue(df: pd.DataFrame) -> str:

    best_product = df.groupby('product')['total'].sum().idxmax()
    return best_product

def avg_revenue_per_category(df: pd.DataFrame) -> pd.Series:
    avg_revenue = df.groupby('category')['total'].mean()
    return  avg_revenue

def filter_expensive_bulk_orders(df: pd.DataFrame) -> pd.DataFrame:
    filter_ex = df[(df['price'] > 50) & (df['quantity'] > 2)]
    return filter_ex



def total_std_deviation(df: pd.DataFrame) -> float:
    return df['total'].std()

# ---------------------------------------------------------------------------
# Run & verify
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    df = create_sales_dataframe(RAW_DATA)
    print("=== Sales DataFrame ===")
    print(df)
    print()

    best = best_product_by_revenue(df)
    print(f"Best product by revenue: {best}")
    print()

    avg = avg_revenue_per_category(df)
    print("=== Avg revenue per category ===")
    print(avg)
    print()

    filtered = filter_expensive_bulk_orders(df)
    print("=== Expensive bulk orders (qty>2, price>50) ===")
    print(filtered)
    print()

    std = total_std_deviation(df)
    print(f"Std deviation of totals: {std:.2f}")

