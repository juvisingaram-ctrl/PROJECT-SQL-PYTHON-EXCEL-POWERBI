import pandas as pd
print(pd.__version__)

import pandas as pd
sales=pd.Series([10000,20000,30000])
print(sales)

import pandas as pd 

sales = pd.Series([10000,20000,30000], index=["jan","feb","mar"])
print(sales)
print(sales["jan"])

import pandas as pd 

data={
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
      
}
df=pd.DataFrame(data)
print(df)

import pandas as pd 

data={
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
      
}
df=pd.DataFrame(data)
print(type(df["Sales"]))
print(type(df[["Sales"]]))


import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
    "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
    "Sales": [10000, 15000, 20000, 25000, 30000],
    "Units": [2, 3, 4, 5, 6]
}

df = pd.DataFrame(data)
print(df.head(3))
print(df.tail(3))

import pandas as pd

data={
     "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
}

df=pd.DataFrame(data)
print(df.shape)
print(df.size)
print(df.ndim)
print(df.columns)
print(df.index)
print(df.dtypes)

import pandas as pd

data={
     "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
}

df=pd.DataFrame(data)
df.info()
print(df.describe())

import pandas as pd

data={
     "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
print(df.sample(n=2,random_state=42))


## pandas part 2
import pandas as pd

data={
     "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
print(df['product'])
print(df[['product','sales','city']])