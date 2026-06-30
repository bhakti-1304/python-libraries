import pandas as pd

df = pd.read_csv(r"C:\Users\rindh\Downloads\data.csv")
'''
print(df) 
print(df.to_string())'''

print(pd.options.display.max_rows)

pd.options.display.max_rows = 999
#print(df)
print(df.head(10))
print(df.tail())
print(df.info())