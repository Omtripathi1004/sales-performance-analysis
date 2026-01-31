# importing libraries 
import sqlite3
import pandas as pd
import numpy as np


conn = sqlite3.connect("supermarket_sales.db")    # making connection with sqlite database

df = pd.read_csv("SuperMarket Analysis.csv",  low_memory=False)   # loading csv file into dataframe

# ensuring that price column or not . As it raise error if column is string or object .

df['Unit price'] = pd.to_numeric(df["Unit price"], errors = 'coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors = 'coerce')
if 'Tax 5%'in df.columns :
    df['Tax 5%'] = pd.to_numeric(df['Tax 5%'] , errors ='coerce')

# creating a column for total revenue

if 'Tax 5%' in df.columns :
    df['revenue'] = (df['Unit price'] * df['Quantity']) + df['Tax 5%']
else :
    df['revenue'] = df['Unit price'] * df['Quantity']  

df.to_sql("supermarket_sales", conn , if_exists= "replace" , index = False)

print(" database and table are created")

df = pd.read_sql('SELECT * FROM supermarket_sales',conn)

print(df.head())

print("\n-----Basic STatistics ---")
print(df[['Unit price','Quantity','revenue']].describe())

# total revenue

total_revenue = df['revenue'].sum()
print("\nTotal Revenue:" , total_revenue)

# revenue by city and branch

c_b_revenue =(df.groupby(['City','Branch'])['revenue'].sum().sort_values(ascending = False))

print("\n Revenue by City and Branch : ", c_b_revenue)

# top 7 products by revenue

top_products = (
    df.groupby('Product line')['revenue'].sum().sort_values(ascending= False).head(7)
)
print(' TOP 7 PRODUCT BY REVENUE :')
print(top_products)

# average invoice value

avg_invoice = df.groupby('Invoice ID')['revenue'].sum().mean()
print(" Average Invoice ID :" , avg_invoice)

conn.close()

