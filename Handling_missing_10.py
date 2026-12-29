import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)

age = df["Age"]
print(age.isnull().sum()) # find missing value 
clean_age = age.dropna()  # remover entire missing record
age = age.fillna(age.mean()) # replace missing value to avarage 
