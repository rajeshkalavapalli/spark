import pandas as pd 

df=pd.read_csv('D:\dataengineer_practice\sales.csv')
print(df)

# “Show the total sales for each product across different regions.”

sales_table = pd.pivot_table(df,index='region', columns='product',values='sales', aggfunc='sum' )

print(sales_table)

sort_tables=sales_table.sort_values(by='sales' , assending=False)
no_null = sales_table.fillna(0)

print(no_null)