import pandas as pd 

# read json 

df = pd.read_json('D:\dataengineer_practice\Day1_Python_Pandas\student.json')
print(df)
# Show only names and science marks where math > 80.
df_filterd = df.loc[df['math']>80, ['math','science']]

print(df_filterd)

