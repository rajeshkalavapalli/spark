import pandas as pd 

name_data = {
    'name': ['rajesh','ram','raj'],
    'age': [20,40,60],
    'city':['ap1','ap2','ap3']
}

df = pd.DataFrame(name_data)
print(df)

df.to_csv('age_city.csv' ,index=False)

# select name only 
print(df['name'])

#select multiple colums age and city 

print(df[['name','age','city']])


#Get the age of Ram using loc.

print(df.loc[1,'age'])

#Get the city of the second row using iloc.

print(df.iloc[0,2])

#Get all rows but only the age column using loc.

print(df.loc[:,['age']])