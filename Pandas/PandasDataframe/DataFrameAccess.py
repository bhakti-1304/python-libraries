import pandas as pd
'''
#Select Multiple Columns in a Pandas Dataframe
#Below are the ways by which we can select multiple columns in a Pandas Dataframe:

#Using Basic Method

# Define a dictionary containing employee data
data = {'Name':['Jai', 'Princi', 'Gaurav', 'Anuj'],
        'Age':[27, 24, 22, 32],
        'Address':['Delhi', 'Kanpur', 'Allahabad', 'Kannauj'],
        'Qualification':['Msc', 'MA', 'MCA', 'Phd']}

# Convert the dictionary into DataFrame 
df = pd.DataFrame(data)

# select two columns
print(df[['Name', 'Qualification']])

# select all rows 
# and second to fourth column
print(df[df.columns[1:4]])

'''

data = {'Name': ['John', 'Alice', 'Bob', 'Eve', 'Charlie'], 
        'Age': [25, 30, 22, 35, 28], 
        'Gender': ['Male', 'Female', 'Male', 'Female', 'Male'], 
        'Salary': [50000, 55000, 40000, 70000, 48000]}
df = pd.DataFrame(data)
print(df)

#1. Accessing Columns From DataFrame
#Access Age Column
age_column = df['Age']
print(age_column)

#2. Accessing Rows by Index
# Access the row at index 1 (second row)
second_row = df.iloc[2]
print(second_row)

#3. Accessing Multiple Rows or Columns
# Access the first three rows and the 'Name' and 'Age' columns
subset = df.loc[0:2, ['Name','Age']]
print(subset)

#4. Accessing Rows Based on Conditions
filtered_data = df[df['Age']>25]
print(filtered_data)

#5. Accessing Specific Cells with at and iat
# Access the 'Salary' of the row with label 2
salary_at_index_2 = df.at[2, 'Salary']
print(salary_at_index_2)









