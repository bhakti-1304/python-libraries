import pandas as pd
import numpy as np

'''
data = {
    "calories":[420,380,970],
    "duration":[50,45,70]
}

df = pd.DataFrame(data)
print(df)

print(df.loc[0])

print(df.loc[[0,1]])

df = pd.DataFrame(data, index=['day1','day2','day3'])
print(df)

print(df.loc['day2'])

#Create a Pandas DataFrame from Lists

names = ["Aparna","Bay","Carlos"]
values = [10,11,12]
degree = ["BCA","MCA","BTECH"]
scores = [90,89,60]

df = pd.DataFrame({'name':names,'degree':degree,'score':scores})
print(df)

#Using zip() function
df = pd.DataFrame(list(zip(names,values)),columns=['Name','Value'])
print(df)

#Using Multidimensioanl List
data = [['Ankit',21],['Berit',54],['Carlos',34],['Dugs',34]]
df = pd.DataFrame(data,index=['A1','B1',"c1",'D1'],columns=['Name','Age'])
print(df)

#Changing Datatypes after creating dataframes
data = [['Tom','Holland',21],['Krish','Naik',34],['Vaishu','Jain',24]]
df = pd.DataFrame(data, columns=['fname','lname','Age'])
df['Age'] = df['Age'].astype(float)
print(df)

#Creating a dataframe from dict using numpyarray
data = {
    'A': np.array([1,2,3,4,5]),
    'B': np.array([11,12,13,14,15]),
    'C': np.array([6,7,8,9,10])
}
df = pd.DataFrame(data)
print(df)

#Creating a dataframe from list of dict

data = [{
    'name':'A','degree':'BCA','score':'90'
}]

df = pd.DataFrame(data)
print(df)

#Example: Creating a DataFrame from a Dictionary

data = {
    'name': ['A','B','C','D'],
    'age': [10,11,12,13]
}
df = pd.DataFrame(data)
print(df)

#Creating a DataFrame from Lists or Arrays

import pandas as pd

# initialize list of lists
data = [['tom', 10], ['nick', 15], ['juli', 14]]

# Create the pandas DataFrame
df = pd.DataFrame(data, columns=['Name', 'Age'])

print(df)

#Create DataFrame from a Dictionary of Series

import pandas as pd

# Initialize data to Dicts of series.
d = {'one': pd.Series([10, 20, 30, 40],
                      index=['a', 'b', 'c', 'd']),
     'two': pd.Series([10, 20, 30, 40],
                      index=['a', 'b', 'c', 'd'])}

# creates Dataframe.
df = pd.DataFrame(d)

print(df)

#Accessing and Modifying the Index

data = {
    'Name':['Aparna','bayok','Cameron','Degs'],
    'Age': [12,34,21,56],
    'Gender': ['Female','Male','Male','Female'],
    'Salary': [12000,34000,56000,56432]
}

df = pd.DataFrame(data)
print(df.index)

#Setting a Custom Index

res = df.set_index('Name')
print(res)

print(df)

#Resetting the Index

data = {
    'Name': ['Aparna','bayok','Cameron','Degs'],
    'Age':  [12,23,34,45]
}

df = pd.DataFrame(data, index=['a','b','c','d'])

print("Original DataFrame: ")
print(df)

df_reset = df.reset_index()

print("After Resetting dataframe: ")
print(df_reset)

#Example 1: Resetting Index of a Pandas DataFrame
import pandas as pd

data = pd.DataFrame({
    'First Name': ['John', 'Jane', 'Emily', 'Michael', 'Sara'],
    'Last Name': ['Doe', 'Smith', 'Jones', 'Brown', 'Davis'],
    'Age': [28, 34, 22, 45, 29],
    'Department': ['HR', 'Finance', 'IT', 'Marketing', 'Sales'],
    'Salary': [55000, 68000, 48000, 75000, 60000]
})

print("Original Employee Dataset:")
print(data.head())

data.set_index("First Name", inplace=True)
print("\nAfter Setting 'First Name' as Index:")
print(data.head())

data.reset_index(inplace=True)
print("\nAfter Resetting Index:")
print(data.head())

#Example 2: Resetting the Index After Filtering Data

import pandas as pd

data = {'ID': [101, 102, 103, 104, 105],
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Emma'],
        'Dept': ['HR', 'IT', 'IT', 'Finance', 'HR'],
        'Salary': [50000, 60000, 65000, 70000, 55000]}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

df_it = df[df['Dept'] == 'IT']
print("\nFiltered DataFrame:")
print(df_it)

df_it = df_it.reset_index(drop=True)
print("\nFiltered DataFrame after reset_index():")
print(df_it)
'''

#Example 3: Resetting Index for Multi-Level DataFrames

data = {'Region': ['North', 'North', 'South', 'South'],
        'City': ['New York', 'Los Angeles', 'Miami', 'Houston'],
        'Population': [8.4, 3.9, 0.4, 2.3]}

df = pd.DataFrame(data)
print(df)

df.set_index(['Region','City'],inplace=True)
print("DataFrame with Multi-Level Index:")
print(df)

df_reset = df.reset_index(level='City')
print("\nDataFrame after resetting the 'City' level of the index:")
print(df_reset)

