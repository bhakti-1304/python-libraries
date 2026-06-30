
'''
data = {'Name': ['John', 'Alice', 'Bob', 'Eve', 'Charlie'], 
        'Age': [25, 30, 22, 35, 28], 
        'Gender': ['Male', 'Female', 'Male', 'Female', 'Male'], 
        'Salary': [50000, 55000, 40000, 70000, 48000]}

df = pd.DataFrame(data)
# Display the entire DataFrame
print(df)

#1. Accessing Columns From DataFrame

age_column = df['Age']
print(age_column)

#2. Accessing Rows by Index

df = df.iloc[2]
print(df)

#3. Accessing Multiple Rows or Columns

subset = df.loc[0:2,['Name','Age']]
print(subset)

#4. Accessing Rows Based on Conditions

filtered_data = df[df['Age'] > 25]
print(filtered_data)

#5. Accessing Specific Cells with at and iat

#Python | Pandas Dataframe.at[ ]

#Pandas at[] is used to return data in a dataframe at the passed location.

#Example #1: In this example, A dataframe is created by passing URL of csv to Pandas .read_csv() method. After that 2nd value in Name column is returned using .at[ ] method. 

# importing pandas module  
import pandas as pd 

# reading csv file from url  
data = pd.read_csv(r"C:\Users\rindh\Downloads\nba.csv") 

# creating position and label variables
position = 2
label = 'Name'
    
# calling .at[] method
output = data.at[position, label]

# display
print(output)



'''
