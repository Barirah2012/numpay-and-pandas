employee_data = {
        'Id': [1, 2, 3, 4],
        'Name': ['Priya', 'Meghna', 'David', 'Lisa'],
        'Role': ['CEO', None, None, None], # Assuming null values for others based on the table
        'Salary': [100, 200, None, None] # Assuming null values for others
    }
import pandas as pd
df = pd.DataFrame(employee_data)
print("Value at Id=2:", df[df['Id'] == 2])
print("\nLast two rows:\n", df.tail(2))
print("\nTotal null values:", df.isnull().sum().sum())
print("\nDataFrame Info:")
df.info()
df_dropped_rows = df.dropna()
print("\nDataFrame after dropping rows with null values:\n", df_dropped_rows)
df_dropped_cols = df.dropna(axis=1)
print("\nDataFrame after dropping columns with null values:\n", df_dropped_cols)
df_dropped_cols = df.dropna(axis=1)
print("\nDataFrame after dropping columns with null values:\n", df_dropped_cols)
df['Role'].fillna('CEO', inplace=True)
print("\nDataFrame after filling nulls in 'Role' column:\n", df)