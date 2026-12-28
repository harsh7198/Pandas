import pandas as pd 

marks = [58,78,96,78,99]
subject = ["maths" , "science" , "physics" , "chemistry" , "biology"]

print(pd.Series(marks, index =subject ))