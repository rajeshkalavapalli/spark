import pandas as pd 

df = pd.read_csv('D:/dataengineer_practice/repractice/students.csv')

print(df)

#Get the subject of the student in row 4 using loc.
get_subject =df.loc[4,'subject']

print(get_subject)

#Get the name and marks for student in row position 5 using iloc.
position=df.iloc[5,[1,3]]
print(position)

# Get all rows but only name and grade columns using loc.
get_all = df.loc[:,['name','grade']]
print(get_all)

#  Get first 3 rows and first 2 columns using iloc.

first_3 = df.iloc[:3,:2]

print(first_3)


#Get the grade of Charlie using loc.
grde_char= df.loc[2,['name','grade']]
print(grde_char)