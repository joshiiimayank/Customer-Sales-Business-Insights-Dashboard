import pandas as pd 
import matplotlib.pyplot as plt
import sqlite3
df= pd.read_csv("data/sales.csv" , encoding="latin1")
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())

print(df.isnull().sum())

df.drop_duplicates(inplace=True)
print(df.shape)

df['Order Date']=pd.to_datetime(df['Order Date'])

total_sales = df['Sales'].sum()
print("Total Sales:", total_sales)

region_sales = df.groupby('Region')['Sales'].sum()
print(region_sales)

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_products)

df['Month'] = df['Order Date'].dt.month
monthly_sales = df.groupby('Month')['Sales'].sum()
print(monthly_sales)

customer_sales = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False)
print(customer_sales.head())

region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

monthly_sales.plot(kind='line')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

category_sales = df.groupby('Category')['Sales'].sum()
category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.ylabel("")
plt.show()

df=pd.read_csv("data/sales.csv",encoding="latin1")
conn=sqlite3.connect("sales.db")
df.to_sql("sales_data",conn,if_exists="replace",index=False)
print(" data inserted successfully")
