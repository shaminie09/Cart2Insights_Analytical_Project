import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Superstore Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("Superstore E-Commerce Analytics")
st.subheader("Sales Performance Dashboard")

# Load datasets
folder = r"C:\Users\Admin\Documents\Shamini\Project1\Data\Cleaned Data"

orders = pd.read_csv(folder + r"\Orders_Cleaned.csv")
order_items = pd.read_csv(folder + r"\Order_items_Cleaned.csv")
customers = pd.read_csv(folder + r"\Customerdata_Cleaned.csv")
products = pd.read_csv(folder + r"\Products_Cleaned.csv")
payments = pd.read_csv(folder + r"\Order_payments_Cleaned.csv")
product_category = pd.read_csv(folder + r"\Product_category_name_Cleaned.csv")

#st.write("Order Items Columns:", order_items.columns.tolist())
#st.write("Products Columns:", products.columns.tolist())
#st.write("Product Category Columns:", product_category.columns.tolist())

# Calculate KPIs
total_sales = order_items["price"].sum()
total_orders = orders["order_id"].nunique()
total_customers = customers["customer_id"].nunique()
average_order_value = total_sales / order_items["order_id"].nunique()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"R${total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Total Customers", f"{total_customers:,}")
col4.metric("Average Order Value", f"R${average_order_value:,.2f}")

st.divider()

# Monthly Sales Analysis
st.subheader("Monthly Sales Trend")

order_items["order_id"] = order_items["order_id"].astype(str)
orders["order_id"] = orders["order_id"].astype(str)

sales_data = pd.merge(
    order_items,
    orders[["order_id", "order_purchase_timestamp"]],
    on="order_id",
    how="inner"
)

sales_data["order_purchase_timestamp"] = pd.to_datetime(
    sales_data["order_purchase_timestamp"],
    errors="coerce"
)

sales_data["month"] = sales_data[
    "order_purchase_timestamp"
].dt.to_period("M").astype(str)

monthly_sales = sales_data.groupby("month")["price"].sum()

fig, ax = plt.subplots(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o", ax=ax)

ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales Value")
ax.tick_params(axis="x", rotation=45)

st.pyplot(fig)

# Category Analysis
st.subheader("Product Category Analysis")

st.write("More interactive charts will be added in the next stage.")
# Category-wise Sales Analysis

st.subheader("Category-wise Sales Analysis")

# Merge order items with products
category_data = pd.merge(
    order_items,
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left")

# Merge with English category names
category_data = pd.merge(
    category_data,
    product_category,
    left_on="product_category_name",
    right_on="ï»¿product_category_name",
    how="left")

# Calculate category-wise sales
category_sales = (
    category_data.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10))

# Display chart
st.bar_chart(category_sales)

# Top 10 Products by Sales

st.subheader("Top 10 Products by Sales")

# Merge order items with product details
product_sales = pd.merge(
    order_items,
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left")

# Calculate sales by product
top_products = (
    product_sales.groupby("product_id")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10))

# Display chart
st.bar_chart(top_products)

# State-wise Sales Analysis

st.subheader("State-wise Sales Analysis")

# Merge order items with orders
state_sales_data = pd.merge(
    order_items,
    orders[["order_id", "customer_id"]],
    on="order_id",
    how="left")

# Merge with customer details
state_sales_data = pd.merge(
    state_sales_data,
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left")

# Calculate state-wise sales
state_sales = (
    state_sales_data.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending=False))

# Display chart
st.bar_chart(state_sales)

# Payment Analysis

st.subheader("Payment Method Analysis")

# Calculate payment method usage
payment_analysis = (
    payments.groupby("payment_type")["order_id"]
    .count()
    .sort_values(ascending=False))

# Display bar chart
st.bar_chart(payment_analysis)

# Display payment summary
st.write("Payment Method Summary")

st.dataframe(
    payment_analysis.reset_index(name="Number of Payments"))