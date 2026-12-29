import pandas as pd

df = pd.read_csv('customers-100.csv')

print(df.columns) # All column names of dataset

name = df['First Name'] # If we want First Name column 
print(name)
print(type(name)) # check type it is series 
print(name.size) # size of series
# other attributes --> index , values , dtype , size , shape , ndim
print(name[0]) # series indexing 
print(name[1])
print(name[2])
print(name[0:5]) # access multiple elements 
print(name.iloc[0])  # iloc --> position based indexing 
print(name.iloc[5])
print(name.iloc[0:10])
print(name.loc[0])  # labbled based indexing
print(name.loc[5])
print(name.loc[0:10])