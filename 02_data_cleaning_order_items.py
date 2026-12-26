import pandas as pd
df = pd.read_csv(r"C:/Users/Admin/Documents/Shamini/Project1/Data/Raw Data/olist_order_items_dataset.csv",encoding='cp1252')
print(df.info())
print(df.isnull().sum())
print(df.dtypes)
print(df.duplicated().sum())
print("Unique order_id:", df['order_id'].nunique())
print("Unique product_id:", df['product_id'].nunique())
print("Unique seller_id:", df['seller_id'].nunique())
df['order_id'] = df['order_id'].str.strip()
df['product_id'] = df['product_id'].str.strip()
df['seller_id'] = df['seller_id'].str.strip()
print(df[['price', 'freight_value']].describe())
print(df.shape)
df = df.drop_duplicates()
df.columns = df.columns.str.strip()
print("Zero prices:", (df['price'] == 0).sum())
print("Negative prices:", (df['price'] < 0).sum())
print("Zero freight:", (df['freight_value'] == 0).sum())
print("Negative freight:", (df['freight_value'] < 0).sum())
Q1 = df['price'].quantile(0.25)
Q3 = df['price'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[(df['price'] < lower) |(df['price'] > upper)]
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower)
print("Upper limit:", upper)
print("Potential outliers:", len(outliers))
print(outliers[['order_id', 'product_id', 'seller_id', 'price']].head(20))
print("-------------------------------sorting price------------------------------------------")
print(outliers['price'].sort_values(ascending=False).head(10))
print("inspect actual products")
print(outliers.loc[  outliers['price'].index[:10], ['order_id', 'product_id', 'seller_id', 'price']])
# Convert shipping_date to datetime format
# df['shipping_limit_date'] = pd.to_datetime(
# df['shipping_limit_date'],
# errors='coerce')
# Check invalid dates
print("Invalid shipping dates:", df['shipping_limit_date'].isna().sum())
# Display date range
print("Earliest shipping date:", df['shipping_limit_date'].min())
print("Latest shipping date:", df['shipping_limit_date'].max())
print("Date column data type:", df['shipping_limit_date'].dtype)
print("Missing dates:", df['shipping_limit_date'].isna().sum())
print("Duplicate shipping dates:", df['shipping_limit_date'].duplicated().sum())
df['shipping_limit_date'] = pd.to_datetime( df['shipping_limit_date'], errors='coerce')
print("Updated data type:", df['shipping_limit_date'].dtype)
df.to_csv(r"C:/Users/Admin/Documents/Shamini/Project1/Data/Cleaned Data/Order_items_Cleaned.csv",index=False)
