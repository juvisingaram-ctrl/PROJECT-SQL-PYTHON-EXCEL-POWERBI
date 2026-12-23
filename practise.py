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

#1.
import pandas as pd
data={
    
    "Sales":[15000,16000,13000,12000,14000]
}
df=pd.DataFrame(data)
print(type(df["Sales"]))
#2.
import pandas as pd
data={
    "Name":("pravalika","rohini","ajith","krishna"),
    "age":(20,20,24,23),
    "marks":(100,100,99,99)
}
df=pd.DataFrame(data)
print(df[["Name","age","marks"]])
#3.
import pandas as pd
data={
    "Name":("pravalika","rohini","ajith","krishna")
}
df=pd.DataFrame(data)
print(df.head(2))
print(df.shape)
#4.
import pandas as pd
data={
    "Name":("pravalika","rohini","ajith","krishna"),
    "age":(20,20,24,23),
    "marks":(100,100,99,99)
}
df=pd.DataFrame(data)
print(df.describe())
## pandas part 2
import pandas as pd

data={
     "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
        "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
        "Sales": [10000, 15000, 20000, 25000, 30000],
        "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
print(df["Product"])
print(df[["Product","Sales","City"]])

import pandas as pd

data={
  "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
   "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
   "Sales": [10000, 15000, 20000, 25000, 30000],
   "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)

print(df.loc[0,"Product"])
print(df.loc[0:2,["Product","Sales"]])

import pandas as pd

data={
  "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
   "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
   "Sales": [10000, 15000, 20000, 25000, 30000],
   "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
print(df.iloc[1,1]) #hyd
print(df.iloc[0:2,:])


import pandas as pd

data={
  "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
   "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
   "Sales": [10000, 15000, 20000, 25000, 30000],
   "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
print(df.at[3,"City"])
print(df.iat[2,3])

import pandas as pd

data={
  "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
   "City": ["Vijayawada", "Hyderabad", "Vijayawada", "Chennai", "Hyderabad"],
   "Sales": [10000, 15000, 20000, 25000, 30000],
   "Units": [2, 3, 4, 5, 6]
}
df=pd.DataFrame(data)
condition=df["Sales"] >= 20000
print(condition)
print(df[condition])



