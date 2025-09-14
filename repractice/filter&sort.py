import pandas as pd 
data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'age': [25, 30, 35, 40, 28],
    'marks': [85, 90, 75, 60, 95],
    'city': ['NY', 'LA', 'NY', 'Chicago', 'LA']
}

df = pd.DataFrame(data)
print(df)

# Get all students whose age is more than 30.

new_data=df[df['age']>30]

print(new_data)

city_data = df[df['city']=='LA']

print(city_data)

# Sort students by age in descending order.

age_sort = df.sort_values(by='age',ascending=False)
print(age_sort)

# Sort students by city and then marks in ascending order.

city_sort = df.sort_values(by=['city','marks'], ascending=[True,True])

print(city_sort)