import pandas as pd
# reindexing means change order of index 
data = {
    'a': 100,
    'b': 200,
    'c': 300,
    'd': 400
}

s = pd.Series(data)
print(s)

# Now , change the index used reindex() function 

s2 = s.reindex(['d','c','b','a'])
print(s2)

# Add null index 
s3 = s.reindex(['a', 'b', 'c', 'd', 'e'], fill_value= 500)
print(s3)

# Sort value 
s = pd.Series([50, 20, 80, 10, 40])
print(s.sort_values())
print(s.sort_values(ascending=False))

# index based sorting 
ss = pd.Series(  
    [100, 200, 300, 400],
    index=['d', 'b', 'a', 'c']
)

print(ss.sort_index())