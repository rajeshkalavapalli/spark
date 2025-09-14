import pandas as pd 

data = {
    'product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Printer', 'Tablet', 'Phone'],
    'price': [75000, 1200, 2500, 15000, 8000, 30000, 45000],
    'stock': [10, 150, 80, 20, 25, 40, 30],
    'category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Electronics', 'Electronics', 'Electronics']
}

df = pd.DataFrame(data)

print(df)

# Get all products priced above 20,000.
task1=df.iloc(df(df[1,'price']>20000))
print(task1)

# Get products where stock is less than 50 and category is 'Electronics'.

# Get products where category is 'Accessories' OR price > 50,000.

# Get products where price is between 10,000 and 50,000, but exclude 'Monitor'.

# Get all products where stock is NOT more than 30.

# Sort all products by price in descending order and display only product and price columns.