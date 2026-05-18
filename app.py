import streamlit as st
import pandas as pd

from database import engine


st.title("Smart Inventory Analytics Dashboard")

products_df = pd.read_sql("SELECT * FROM products", engine)
sales_df = pd.read_sql("SELECT * FROM sales", engine)


st.header("Key Performance Indicators")

total_products = len(products_df)
total_sales_records = len(sales_df)
total_units_sold = sales_df["units_sold"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", total_products)
col2.metric("Sales Records", total_sales_records)
col3.metric("Units Sold", total_units_sold)


st.header("Top-Selling Products")

top_products = (
    sales_df.groupby("product_name")["units_sold"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)


st.header("Sales by Category")

category_sales = (
    sales_df.groupby("category")["units_sold"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)


st.header("Weekend vs Weekday Sales")

weekend_sales = (
    sales_df.groupby("is_weekend")["units_sold"]
    .sum()
)

weekend_sales.index = weekend_sales.index.map({
    0: "Weekday",
    1: "Weekend"
})

st.bar_chart(weekend_sales)


st.header("Daily Sales Trend")

daily_sales = (
    sales_df.groupby("sales_date")["units_sold"]
    .sum()
)

st.line_chart(daily_sales)


st.header("Products Table")
st.dataframe(products_df.head(20))


st.header("Sales Table")
st.dataframe(sales_df.head(20))