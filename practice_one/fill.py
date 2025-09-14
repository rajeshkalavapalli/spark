import pandas as pd 

df = pd.read_csv('D:\dataengineer_practice\Day1_Python_Pandas\employees.csv')

print(df)

# fill salary column  with avg 

df['salary'] = df['salary'].fillna(df['salary'].mean())
print(df['salary'])

# fill nan with didfrnt coulums with diffrent values 
df = df.fillna({'salary':1000,'city':'venkatagiri'})
print(df)