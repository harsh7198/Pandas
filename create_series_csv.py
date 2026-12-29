import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
age = df["Age"]
print(age) # creating series from csv
# accessing elements
print(age.head(10)) # first 10
print(age.tail(10)) # last 10 
print(age[0])
print(age[1])
print(age.mean())
print(age.max())
print(age.min())
print(age.sum())
print(age.count())
print(age.dtype)
print(age.shape)
print(age.size)
print(age.ndim)