import pandas as pd 

# read the json 
df = pd.read_json('D:\dataengineer_practice\Day1_Python_Pandas\student.json')

# handling missing value 
# method 1
cleaned_df = df.dropna()

print(cleaned_df)

# method 2

# if i want to fill value with 0 
fill_zero = df.fillna(0)
print(fill_zero)

# fill with avarage 

df['math'] = df['math'].fillna(df['math'].mean())

print(df)