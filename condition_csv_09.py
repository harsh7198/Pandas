import pandas as pd 

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
Age = df["Age"]
result = Age[Age > 30] # return only whose age greater than 30
print(result)  
young = df[df["Age"] < 18]
print(young[["Name","Age"]].head()) 