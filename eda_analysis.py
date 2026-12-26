import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("EDA Analysis Started")
# Load all 9 cleaned datasets


# Cleaned Data folder
folder = r"C:\Users\Admin\Documents\Shamini\Project1\Data\Cleaned Data"

customers = pd.read_csv(folder + r"\Customerdata_Cleaned.csv")
geolocation = pd.read_csv(folder + r"\Geolocation_Cleaned.csv")
order_items = pd.read_csv(folder + r"\Order_items_Cleaned.csv")
order_payments = pd.read_csv(folder + r"\Order_payments_Cleaned.csv")
order_reviews = pd.read_csv(folder + r"\Order_reviews_Cleaned.csv")
orders = pd.read_csv(folder + r"\Orders_Cleaned.csv")
product_category = pd.read_csv(folder + r"\Product_category_name_Cleaned.csv")
products = pd.read_csv(folder + r"\Products_Cleaned.csv")
sellers = pd.read_csv(folder + r"\Sellers_Cleaned.csv")

#Display dataset dimensions
print("\nAll 9 datasets loaded successfully!")

print("Customers:", customers.shape)
print("Geolocation:", geolocation.shape)
print("Order Items:", order_items.shape)
print("Order Payments:", order_payments.shape)
print("Order Reviews:", order_reviews.shape)
print("Orders:", orders.shape)
print("Product Category:", product_category.shape)
print("Products:", products.shape)
print("Sellers:", sellers.shape)

# --------------------------------
# SALES ANALYSIS
# --------------------------------

print("\n========== SALES ANALYSIS ==========")

# 1. Total Sales
total_sales = order_items["price"].sum()
print("Total Sales:", round(total_sales, 2))

# 2. Total Orders
total_orders = orders["order_id"].nunique()
print("Total Orders:", total_orders)

# 3. Average Order Value
average_order_value = total_sales / order_items["order_id"].nunique()
print("Average Order Value:", round(average_order_value, 2))

# 4. Highest Order Value
order_sales = order_items.groupby("order_id")["price"].sum()

highest_order_value = order_sales.max()
print("Highest Order Value:", round(highest_order_value, 2))