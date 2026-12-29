import pandas as pd 

marks = pd.Series([98,85,65,25,74])

print(marks.rank()) # rank wise asign 
print(marks.rank(ascending= False))  # give 1st rank to higher value 

# For tie value , different method of ranking 
# marks.rank(method='min')
# marks.rank(method='max')
# marks.rank(method='first')
# marks.rank(method='dense')