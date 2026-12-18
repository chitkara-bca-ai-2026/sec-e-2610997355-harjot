import pandas as pd
df=pd.read_csv("./Python/LAB29/Solution29.csv")
print(df)
print(f"Shape:{df.shape}")
print(f"First 5 rows:{df.head()}")
min=float(input("Enter minimum amount to filter:"))
print(f"---Transactions with Amount>={min}---")
g=df[df["Amount"]>min]
if g.size==0:
    print(f"No Transaction above {min}")
else:
    print(g)
c=input("Enter City name to filter:")
print(f"---Transactions in {c} with Amount>{min}---")
h=df[(df["City"]==c)&(df["Amount"]>min)]
print(h)
