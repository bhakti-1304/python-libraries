import pandas as pd

data = pd.read_csv(r'C:\Users\rindh\Downloads\employees.csv')

bool_series = pd.isnull(data['Team'])
missing_values_count = bool_series.sum()
filtered_data = data[bool_series]

print("Count of missing values in 'Team':", missing_values_count)
print("Rows with missing 'Team':")
print(filtered_data)

