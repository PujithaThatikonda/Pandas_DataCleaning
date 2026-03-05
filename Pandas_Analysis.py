import pandas as pd

data = {
    'transaction_id': range(1, 21),
    'date': pd.date_range('2024-10-01', periods=20, freq='D'),
    'region': ['North', 'South', 'East', 'West', None, 'North', 'South', None, 'East', 'West',
               'North', 'South', 'East', 'West', 'North', None, 'East', 'West', 'North', 'South'],
    'product_category': ['Electronics', 'Clothing', None, 'Books', 'Electronics', 'Home', 
                         'Clothing', 'Books', 'Electronics', None, 'Home', 'Clothing', 
                         'Books', 'Electronics', 'Home', 'Clothing', 'Books', 'Electronics', 
                         'Home', 'Clothing'],
    'sales_amount': [1200, 450, 890, None, 1500, 670, None, 340, 2100, 780, 
                     560, None, 420, 1800, 920, 510, 380, None, 1100, 640],
    'quantity': [2, 5, 3, 1, None, 4, 2, 3, 1, 5, 
                 3, 2, None, 1, 4, 3, 2, 1, None, 4],
    'customer_age': [25, 34, None, 45, 29, None, 38, 52, 27, 41, 
                     33, None, 48, 26, 35, 42, None, 31, 39, 44],
    'payment_method': ['Credit Card', 'UPI', 'Cash', 'Debit Card', 'Credit Card', 
                       'UPI', 'Cash', None, 'Credit Card', 'UPI', 'Debit Card', 
                       'Cash', 'Credit Card', None, 'UPI', 'Cash', 'Debit Card', 
                       'Credit Card', 'UPI', None]
}

df = pd.DataFrame(data)
#Display basic information
print(f"Basic information:{df.info()}\n")
#Count missing values in each column using
print(df.isna().sum())
#Region & Product_category: Fill with mode (most frequent value)
df[['region','product_category']]=df[['region','product_category']].fillna(df[['region','product_category']].mode().iloc[0])
print(df[['region','product_category']])
#Sales_amount: Fill with median
df['sales_amount']= df['sales_amount'].fillna(df['sales_amount'].median())
print(df['sales_amount'])
#Quantity: Fill using forward fill (ffill)
df['quantity']=df['quantity'].ffill()
print(df['quantity'])
#Customer_age: Fill with mean (rounded to integer)
df['customer_age']=df['customer_age'].fillna(round(df['customer_age'].mean()))
print(df['customer_age'])
#Payment_method: Drop rows where payment_method is missing
df.dropna(subset=['payment_method'],inplace=True)
print(df['payment_method'])
#Verify no missing values remain using df.isna().sum()
print(df.isna().sum())
#Calculate total sales by region
print(df.groupby('region')['sales_amount'].sum())
#Calculate total sales by region
print(df.groupby('product_category')['sales_amount'].mean())
#Group by both region and product_category, calculate total sales and quantity, then use reset_index()
print(df.groupby(['region','product_category'])[['sales_amount','quantity']].sum().reset_index())
#Display top 3 region-product combinations by sales
print(df.groupby(['region','product_category'])['sales_amount'].sum().sort_values(ascending=False).head(3))
#Create a function sales_range() that returns max - min of sale
def sales_range(x):
    return x.max()-x.min()
#Apply it to find sales range for each region
print(df.groupby('region')['sales_amount'].agg(sales_range))
#Use .agg() to calculate multiple metrics by region
print(df.groupby('region').agg({
    'sales_amount':['sum','mean','max'],
    'quantity':['sum','min']
}))