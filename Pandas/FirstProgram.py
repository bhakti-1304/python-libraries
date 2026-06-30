import pandas as pd

#Printing version of pandas installed
print(pd.__version__)

mydataset = {
    'cars': ['MERCEDES','BMW'],
    'passings': [3,4]
}

myvar = pd.DataFrame(mydataset)
 
print(myvar)