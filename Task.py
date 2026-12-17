import pandas as pd
Task={
     "Order_id":range(1,21),
     "Product":["mobile","tv","laptop","tablet","earpods","tv","laptop","tablet",
                "earpods","mobile","tv","laptop","earpods","mobile",
                "laptop","tablet","earpods","mobile","tv","earpods"],
     "Category":["Electronics"]*20,
     "City":["Mumbai","Chennai","Hyderabad","Bangalore","Delhi","Chennai","Hyderabad",
             "Bangalore","Delhi","Mumbai","Chennai","Hyderabad","Delhi","Mumbai",
             "Chennai","Hyderabad","Bangalore","Hyderabad","Bangalore","Delhi"],
    "Quantity":[2,3,4,1,4,2,5,2,4,2,3,2,2,1,2,1,3,4,1,3],
    "Price":[10000,20000,60000,30000,8000,13500,
             10000,20000,60000,30000,8000,13500,
             10000,20000,60000,8000,13500,
             20000,60000,30000],
    "Month":["Jan","Jun","Apr","Sep","Oct","Dec",
             "Jun","Jan","Apr","Sep","Oct","Dec",
             "Jan","Jun","Apr","Oct",
             "Sep","Oct","Dec","Apr"]
    }
df=pd.DataFrame(Task)
print("\nHead function:",df.head(6))
print("\nTail function:",df.tail(6))
print("\nshape function:",df.shape)
print("\ndataset information:",df.info())
print("\ndescribe the dataset:",df.describe())
print("\nMissing values:",df.isnull().sum())
df=df.fillna(0)
df=df.drop_duplicates()
df["Total_amount"]=df['Quantity']*df['Price']
print("\nfiltering:")
print(df[df["Total_amount"]>30000])
print("\nsoring:")
print(df.sort_values("Total_amount",ascending=False).head(3))
print("\nproduct wise:")
print(df.groupby("Product")["Total_amount"].sum())
print("\ncity wise:")
print(df.groupby("City")["Total_amount"].sum())
print("\nmonth wise")
print(df.groupby("Month")["Total_amount"].sum())
print("\nTotal revenue:",df["Total_amount"].sum())
print("\nAverage value:",df["Total_amount"].mean())
print("\nHIGHEST REVENUE PRODUCT:")
print(df.groupby("Product")["Total_amount"].sum().idxmax())
print("\nCITY WITH HIGHEST SALES:")
print(df.groupby("City")["Total_amount"].sum().idxmax())
print("\nHIGHEST REVENUE MONTH")
print(df.groupby("Month")["Total_amount"].sum().idxmax())





















































































































































































