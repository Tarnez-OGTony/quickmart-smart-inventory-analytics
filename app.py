import streamlit as st
import pandas as pd

from database import engine


# Page Title
st.title("Smart Inventory Analytics Dashboard")


# Load Data
products_df = pd.read_sql("SELECT * FROM products", engine)
sales_df = pd.read_sql("SELECT * FROM sales", engine)


# KPI Section
st.header("Key Performance Indicators")

total_products = len(products_df)
total_sales_records = len(sales_df)
total_units_sold = sales_df["units_sold"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", total_products)
col2.metric("Sales Records", total_sales_records)
col3.metric("Units Sold", total_units_sold)


# Product Data Preview
st.header("Products Table")
st.dataframe(products_df.head(20))


# Sales Data Preview
st.header("Sales Table")
st.dataframe(sales_df.head(20))