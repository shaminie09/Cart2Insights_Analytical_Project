import pandas as pd
df = pd.read_csv(r"C:/Users/Admin/Documents/Shamini/Project1/Data/Raw Data/olist_customers_dataset.csv",encoding='cp1252')
print(df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates completed")
print(df.isnull().sum())
print("checking null value")
df.columns = df.columns.str.strip()
print(df.info())
df.to_csv(r"C:/Users/Admin/Documents/Shamini/Project1/Data/Cleaned Data/Customerdata_Cleaned.csv",index=False)
                                