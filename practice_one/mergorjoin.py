import pandas as pd 

df = pd.read_csv('D:\dataengineer_practice\Day1_Python_Pandas\employees.csv')

print(df)

# new dataframe creat  manually 

dept_data = {
    'department': ['IT', 'HR', 'Finance', 'Sales'],
    'manager': ['Ramesh', 'Priya', 'Vikram', 'Sonia'],
    'location': ['Pune', 'Delhi', 'Mumbai', 'Chennai']
}

dept_df = pd.DataFrame(dept_data)
print(dept_df)


merged_df = pd.merge(df,dept_df, on='department', how='left')
print(merged_df)