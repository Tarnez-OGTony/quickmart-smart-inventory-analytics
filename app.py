import streamlit as st
import pandas as pd

from database import engine


# Page Config
st.set_page_config(
    page_title="QuickMart Executive Dashboard",
    layout="wide"
)


# Branding Images
st.sidebar.image(
    "images/quickmart_logo.png",
    use_container_width=True
)

st.image(
    "images/quickmart_banner.jpg",
    use_container_width=True
)


# Dashboard Title
st.title("QuickMart Smart Inventory Analytics Dashboard")

st.markdown(
    """
    ### AI-Driven Retail Intelligence Platform
    """
)


# Load Data
products_df = pd.read_sql("SELECT * FROM products", engine)
sales_df = pd.read_sql("SELECT * FROM sales", engine)


# Sidebar Filters
st.sidebar.header("Dashboard Filters")

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(products_df["category"].unique().tolist())
)

selected_supplier = st.sidebar.selectbox(
    "Select Supplier",
    ["All"] + sorted(products_df["supplier"].unique().tolist())
)


# Apply Filters
filtered_products = products_df.copy()

if selected_category != "All":
    filtered_products = filtered_products[
        filtered_products["category"] == selected_category
    ]

if selected_supplier != "All":
    filtered_products = filtered_products[
        filtered_products["supplier"] == selected_supplier
    ]


filtered_sales = sales_df.merge(
    filtered_products[["id"]],
    left_on="product_id",
    right_on="id"
)


# Empty Filter Protection
if filtered_sales.empty:
    st.warning(
        "No records match the selected filter combination."
    )
    st.stop()


# KPI Section
st.header("Key Performance Indicators")

total_products = len(filtered_products)
total_sales_records = len(filtered_sales)
total_units_sold = filtered_sales["units_sold"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", total_products)
col2.metric("Sales Records", total_sales_records)
col3.metric("Units Sold", total_units_sold)


# Executive Insights
st.header("Executive Insights")

top_category = (
    filtered_sales.groupby("category")["units_sold"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

top_supplier = (
    filtered_sales.merge(
        filtered_products[["id", "supplier"]],
        left_on="product_id",
        right_on="id"
    )
    .groupby("supplier")["units_sold"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

high_reorder_count = len(
    filtered_products[
        filtered_products["base_sale_rate"] >= 38
    ]
)

weekend_total = filtered_sales[
    filtered_sales["is_weekend"] == 1
]["units_sold"].sum()

weekday_total = filtered_sales[
    filtered_sales["is_weekend"] == 0
]["units_sold"].sum()

st.write(f"**Top-performing category:** {top_category}")
st.write(f"**Highest-impact supplier:** {top_supplier}")
st.write(f"**High-priority reorder candidates:** {high_reorder_count}")

st.write(
    f"**Weekend demand comparison:** "
    f"Weekend units sold = {weekend_total}, "
    f"Weekday units sold = {weekday_total}"
)


# Top Selling Products
st.header("Top-Selling Products")

top_products = (
    filtered_sales.groupby("product_name")["units_sold"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)


# Top Selling Products Heatmap
st.header("Top Selling Products Heatmap")

top_product_names = top_products.index.tolist()

heatmap_df = filtered_sales[
    filtered_sales["product_name"].isin(top_product_names)
]

heatmap_pivot = heatmap_df.pivot_table(
    values="units_sold",
    index="product_name",
    columns="day_of_week",
    aggfunc="sum",
    fill_value=0
)

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

heatmap_pivot = heatmap_pivot.reindex(
    columns=day_order
)

st.dataframe(
    heatmap_pivot.style.background_gradient(cmap="Greens")
)


# Sales by Category
st.header("Sales by Category")

category_sales = (
    filtered_sales.groupby("category")["units_sold"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)


# Weekend vs Weekday Analysis
st.header("Weekend vs Weekday Sales")

weekend_sales = (
    filtered_sales.groupby("is_weekend")["units_sold"]
    .sum()
)

weekend_sales.index = weekend_sales.index.map({
    0: "Weekday",
    1: "Weekend"
})

st.bar_chart(weekend_sales)


# Daily Sales Trend
st.header("Daily Sales Trend")

daily_sales = (
    filtered_sales.groupby("sales_date")["units_sold"]
    .sum()
)

st.line_chart(daily_sales)


# Store-Level Forecasting
st.header("Store-Level Demand Forecast")

forecast_df = daily_sales.reset_index()
forecast_df.columns = [
    "sales_date",
    "units_sold"
]

forecast_df["sales_date"] = pd.to_datetime(
    forecast_df["sales_date"]
)

forecast_df["7_day_moving_average"] = (
    forecast_df["units_sold"]
    .rolling(window=7)
    .mean()
)

latest_forecast = forecast_df[
    "7_day_moving_average"
].iloc[-1]

st.metric(
    "Projected Next-Day Store Demand",
    int(latest_forecast)
)

st.line_chart(
    forecast_df.set_index("sales_date")[
        ["units_sold", "7_day_moving_average"]
    ]
)


# Products Preview
st.header("Products Table")
st.dataframe(filtered_products.head(20))


# Sales Preview
st.header("Sales Table")
st.dataframe(filtered_sales.head(20))


# Low Inventory Alerts
st.header("Low Inventory Alerts")

low_inventory_df = filtered_products[
    filtered_products["base_sale_rate"] > 30
]

st.dataframe(
    low_inventory_df[
        [
            "product_name",
            "category",
            "base_sale_rate",
            "supplier"
        ]
    ]
)


# Supplier Analytics
st.header("Supplier Analytics")

supplier_counts = (
    filtered_products["supplier"]
    .value_counts()
    .sort_values(ascending=False)
)

st.subheader("Products Supplied by Supplier")

st.bar_chart(supplier_counts)


supplier_sales = (
    filtered_sales.merge(
        filtered_products[["id", "supplier"]],
        left_on="product_id",
        right_on="id"
    )
    .groupby("supplier")["units_sold"]
    .sum()
    .sort_values(ascending=False)
)

st.subheader("Total Units Sold by Supplier")

st.bar_chart(supplier_sales)


# Reorder Recommendation Engine
st.header("Reorder Recommendations")

reorder_df = filtered_products[
    filtered_products["base_sale_rate"] >= 30
].copy()


def determine_priority(rate):
    if rate >= 38:
        return "High"
    elif rate >= 34:
        return "Medium"
    else:
        return "Low"


reorder_df["priority"] = reorder_df[
    "base_sale_rate"
].apply(determine_priority)

st.dataframe(
    reorder_df[
        [
            "product_name",
            "category",
            "base_sale_rate",
            "supplier",
            "priority"
        ]
    ]
)


