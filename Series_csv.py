import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)

print(df.head(10))  # print the first 5 rows 
print(df.tail()) # print last five rows