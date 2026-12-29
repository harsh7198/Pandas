import pandas as pd 
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
Age = df["Age"]
print(Age)
# performed mathemetical operation 
print("Sum is :",Age.sum())
print("Mean is :",Age.mean())
print("Max Age is :",Age.max())
print("Min Age is :",Age.min())
print("Total count :",Age.count())
print("Median Age :",Age.median())

print(df.columns)
Sex = df['Sex']
print(Sex.unique()) # unique values in datasex specific column
print(Sex.nunique()) # number of unique values
print(Sex.value_counts()) # count values of given column 

# sorting Series 
print(Age.sort_values().head(10)) 
print(Age.sort_values(ascending= False).head(10))

#filtering Series 
print(Age[Age >= 30])
# Multiple condition
print((Age[(Age > 20) & (Age < 40)]))

# Missing values 
print(df["Age"].isnull().sum())

# Delete missing values rows
clean_age = Age.dropna()

# Replace with mean 
Age = Age.fillna(Age.mean)

# Check non missing values
print(df['Age'].notnull())