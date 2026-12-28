import pandas as pd 

marks = {
    "harsh" : 99,
    "Niket" : 58,
    "Dhruv" : 78
}

marks_series = pd.Series(marks)
print(marks_series)