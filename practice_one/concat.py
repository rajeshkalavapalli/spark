import pandas as pd 

df1 = pd.read_csv('D:\dataengineer_practice\Day1_Python_Pandas\employees.csv')

print(df1)

df2 =pd.read_csv('D:\dataengineer_practice\employees_new.csv')
print(df2)

concat_df =pd.concat([df1,df2])
print(concat_df)