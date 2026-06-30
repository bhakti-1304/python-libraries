import pandas as pd
'''
#Creating a series
a = [1,2,3]

myvar = pd.Series(a)

print(myvar)

print(myvar[0])

#cretaing a label
myvar1 = pd.Series(a, index=['x','y','z'])
print(myvar1)

print(myvar1['x'])

#key/value objects as series

calories = {'day1':480, 'day2':670,'day3':890}
d = pd.Series(calories)
print(d)

'''

#Example #1: Use Series.iloc attribute to perform indexing over the given Series object.

# importing pandas as pd
import pandas as pd

# Creating the Series
sr = pd.Series(['New York','Argentina','Latina','Rome'])

# Creating the row axis labels
sr.index = ['city1','city2','city3','city4']

# Print the series
print(sr)

# slice the object element in the 
# passed range
t = sr.iloc[0:2]
print(t)

#Example 2 : Use Series.iloc attribute to perform indexing over the given Series object

# Creating the Series
sr = pd.Series(['1/1/2018', '2/1/2018', '3/1/2018', '4/1/2018'])

# Creating the row axis labels
sr.index = ['Day 1', 'Day 2', 'Day 3', 'Day 4']

# Print the series
print(sr)

# slice the object element in the 
# passed range
m  = sr.iloc[1:3]
print(m)