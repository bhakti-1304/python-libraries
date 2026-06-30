import pandas as pd

#1.1 Indexing a Dataframe using indexing operator [] 

data = pd.read_csv(r"C:\Users\rindh\Downloads\nba.csv", index_col = "Name")
print("Dataset")
print(data.head(5))

first = data['Age']
print("\nSingle Selected Column from dataset: ")
print(first.head(5))

#1.2  Selecting Multiple Columns

first = data[['Name','College','Salary']]
print("\nMultiple Columns Selected from Dataset: ")
print(first.head(5))


#2. Indexing a DataFrame using .loc[ ]

#2.1. Example: Extracting single Row

data = pd.read_csv(r"C:\Users\rindh\Downloads\nba.csv", index_col = 'Name')
# retrieving row by loc method 
first = data.loc["Avery Bradley"] 
second = data.loc["R.J. Hunter"] 

print(first, "\n\n\n", second)

#Examples of Extracting rows using .loc[]

#2.2. Multiple parameters

rows = data.loc[["Avery Bradley", "R.J. Hunter"]]
print(type(rows))
print(rows)

#2.3 Selecting Specific Rows and Columns

selection = data.loc[["Avery Bradley", "R.J. Hunter"], ["Team", "Number", "Position"]]
print(selection)

#2.4  Selecting All Rows and Specific Columns

all_rows_specific_columns = data.loc[:, ["Team", "Position", "Salary"]]
print(all_rows_specific_columns)

#2.5 Extracting multiple rows with same index

data1 = pd.read_csv(r"C:\Users\rindh\Downloads\nba.csv", index_col = "Team")
rows1 = data1.loc["Utah Jazz"]
print(type(rows1))
print(rows1)

#2.6 Extracting rows between two index labels

rows = data.loc["Avery Bradley":"Isaiah Thomas"]
print(type(rows))
print(rows)

#Using loc[]
#Pandas DataFrame loc Property

#2.7 Select a Single Row and Column By Label using loc[]

# Creating the DataFrame
df = pd.DataFrame({'Weight': [45, 88, 56, 15, 71],
                   'Name': ['Sam', 'Andrea', 'Alex', 'Robin', 'Kia'],
                   'Age': [14, 25, 55, 8, 21]})

# Create the index
index_ = ['Row_1', 'Row_2', 'Row_3', 'Row_4', 'Row_5']

# Set the index
df.index = index_

# Print the DataFrame
print("Original DataFrame:")
print(df)

# Corrected selection using loc for a specific cell
result = df.loc['Row_2', 'Name']

# Print the result
print("\nSelected Value at Row_2, Column 'Name':")
print(result)

#2.8 Select Multiple Rows and Columns

# Creating the DataFrame
df = pd.DataFrame({"A":[12, 4, 5, None, 1],
                "B":[7, 2, 54, 3, None],
                "C":[20, 16, 11, 3, 8],
                "D":[14, 3, None, 2, 6]})

# Create the index
index_ = ['Row_1', 'Row_2', 'Row_3', 'Row_4', 'Row_5']

# Set the index
df.index = index_

# print the dataframe
print("\n Original Dataframe: ")
print(df)

# Corrected column names ('A' and 'D') in the result
result = df.loc[:,['A','D']]

#print result
print(result)

#2.9 Select Between Two Rows or Columns
# Select Rows Between 'Row_2' and 'Row_4'
selected_rows = df.loc['Row_2':'Row_4']
print("\nSelected Rows:")
print(selected_rows)

#2.10
# Select Columns 'B' through 'D'
selected_columns = df.loc[:, 'B':'D']
print("\nSelected Columns:")
print(selected_columns)

#2.11 Select Alternate Rows or Columns
# Select Alternate Rows
alternate_rows = df.iloc[::2]
print("\nAlternate Rows:")
print(alternate_rows)

# Select Alternate Columns
alternate_columns = df.iloc[:, ::2]
print("\nAlternate Columns:")
print(alternate_columns)

#2.12: Using Conditions with Pandas loc
# Using Conditions with loc
# Example: Select rows where column 'A' is greater than 5

selected_rows = df.loc[df['A' > 5]]
print("\nRows where column 'A' is greater than 5:")
print(selected_rows)

# Example: Select rows where column 'B' is not null
non_null_rows = df.loc[df['B'].notnull()]
print("\nRows where column 'B' is not null:")
print(non_null_rows)

#3. Indexing a DataFrame using .iloc[ ] 
#3.1 Selecting rows using Pandas .iloc and loc
data = pd.read_csv(r"C:\Users\rindh\Downloads\nba.csv")
row1 = data.loc[3]
print(row1)
row2 = data.iloc[3]
print(row2)
print(row1 == row2)

#3.2 Selecting Multiple Rows using Pandas .iloc[] in Python
row1 = data.iloc[[4,5,6,7]]
print(row1)

#3.3  Selecting Specific Rows and Columns by Position
selection = data.iloc[[3, 4], [1, 2]]
print(selection)

#3.4  Selecting All Rows and Specific Columns by Position

selection = data.iloc[:, [1, 2]]
print(selection)

#3.5
row2 = data.iloc[4:8]
print(row2)

#3.6 Select Rows by Name or Index usingPandas .iloc[] in Python
# Creating a sample DataFrame
data = pd.DataFrame({
    'Name': ['Geek1', 'Geek2', 'Geek3', 'Geek4', 'Geek5'],
    'Age': [25, 30, 22, 35, 28],
    'Salary': [50000, 60000, 45000, 70000, 55000]
})

# Setting 'Name' column as the index for clarity
data.set_index('Name', inplace=True)

# Displaying the original DataFrame
print("Original DataFrame:")
print(data)

# Extracting a single row by index
row_alice = data.iloc[0, :]
print("\nExtracted Row (Geek1):")
print(row_alice)

# Extracting multiple rows using a slice
rows_geek2_to_geek3 = data.iloc[1:3, :]
print("\nExtracted Rows (Geek2 to Geek3):")
print(rows_geek2_to_geek3)

#4. Other Useful Indexing Methods
#4.1 .head(): Returns the first n rows of a DataFrame
print(data.head(5))

#4.2 .tail(): Returns the last n rows of a DataFrame
print(data.tail(5))

#4.3 .at[]: Access a single value for a row/column label pair
value = data.at["Avery Bradley", "Age"]
print(value)

#4.4 .query(): Query the DataFrame using a boolean expression
result = data.query("Age > 25 and College == 'Duke'")
print(result)










