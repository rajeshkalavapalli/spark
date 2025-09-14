import pandas as pd 

# Create a DataFrame with columns:
# product, price, quantity (at least 4 rows)

data={'product':['produc-x','product-y','product-z'], 'price':[25,45,75], 'Qantity':[2,7,9] }

df=pd.DataFrame(data)

print(df)

df.to_csv('product.csv',index=False)