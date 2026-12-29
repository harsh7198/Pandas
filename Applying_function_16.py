import pandas as pd 

country = pd.Series(['India', 'USA', 'UK', 'India'])

result = country.map({ # map() is used to change value according to mapping or function
    'India': 'IN',
    'USA': 'US',
    'UK': 'GB'
})

print(result)

# Applying Function 
marks = pd.Series([40, 50, 60, 70, 80])
result = marks.map(lambda x: x + 5)
print(result)


# apply() function  : also apply the function to element 
marks_1 = pd.Series([40, 50, 60, 70, 80])
result_1 = marks_1.apply(lambda x: x + 5)
print(result_1)

# transform() : transforming the series , return same shape of original series
marks_2 = pd.Series([40, 50, 60, 70, 80])
result_2 = marks_2.transform(lambda x: x + 10)
print(result_2)

