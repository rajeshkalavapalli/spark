import pandas as pd

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'salary': [50000, 60000, 70000, 80000, 90000],
    'bonus': [5000, 7000, 6000, 8000, 9000]
}

df = pd.DataFrame(data)
print(df)


df['total_income'] = df.apply(lambda x: x['salary']+x['bonus']+(x['salary']*0.1), axis=1)
print(df['total_income'])