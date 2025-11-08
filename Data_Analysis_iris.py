import pandas as pd

df = pd.read_csv('Iris.csv')

print(f'\nNumber of rows: {df.shape[0]}')

print(f'\nNumber of Columns: {df.shape[1]}')

print('\ncolumn names:')
print(df.columns.tolist())

print(f'\nMinimum values of data: {df.min()}')

print(f'\nMaximum values of data: {df.min()}')