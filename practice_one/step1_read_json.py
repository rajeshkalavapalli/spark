import pandas as pd 

df = pd.read_json('D:\dataengineer_practice\Day1_Python_Pandas\student.json')

print('student JSON final result:')
print(df)

cleaned_df = df.dropna()
print(cleaned_df)