import pandas as pd

from database import engine


products_query = "SELECT * FROM products"
sales_query = "SELECT * FROM sales"


products_df = pd.read_sql(products_query, engine)
sales_df = pd.read_sql(sales_query, engine)


products_df.to_csv("data/products.csv", index=False)
sales_df.to_csv("data/sales.csv", index=False)


print("products.csv and sales.csv exported successfully!")