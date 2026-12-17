import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
supermarket={
    "Date":["2026-01-05","2026-01-10","2026-01-15","2026-02-03",
            "2026-02-12","2026-02-20",
            "2026-03-05","2026-03-15","2026-03-25"
            ],
    "Product":["rice","oil","sugar","rice","oil","sugar","rice","oil","sugar"],
    "City":["chennai","madurai","tenkasi",
            "madurai","chennai","tenkasi",
            "tenkasi","madurai","chennai"
            ],
    "Quantity":[10,5,8,12,7,15,20,10,12],
    "Price":[60,150,45,60,150,45,60,150,45]
}
df=pd.DataFrame(supermarket)
print(df)
df["Revenue"]=df["Quantity"]*df["Price"]
df["Date"]=pd.to_datetime(df["Date"])
df["Month"]=df["Date"].dt.month_name()
AB=df["Quantity"].to_numpy()
print("\nTASK 1:")
print("\nTotal quantity:",np.sum(AB))
print("\nAverage quantity:",np.mean(AB))
print("\nMaximum quantity:",np.max(AB))
print("\nMinimum quantity:",np.min(AB))
print("\nstandard deviation quantity:",np.std(AB))
print("\ngreater than average quantity:",AB[AB>np.mean(AB)])
print("\nTASK 2:")
print("\nTotal revenue:")
print(df["Revenue"].sum())
print("\nproduct wise revenue:")
print(df.groupby("Product")["Revenue"].sum())
print(df.groupby("City")["Revenue"].idxmax())
print(df.groupby("Month")["Revenue"].idxmax())
print("SORT PRODUCT BY REVENUE:")
print(df.sort_values("Product")["Revenue"].sum())
print("HIGHEST REVENUE PRODUCT:")
print(df.groupby("Product")["Revenue"].sum().idxmax())
print("TASK3:")
product_revenue=df.groupby("Product")["Revenue"].sum()
plt.bar(product_revenue.index,product_revenue.values)
plt.title("product wise revenue")
plt.xlabel("product")
plt.ylabel("Revenue")
plt.show()
month_revenue=df.groupby("Month")["Revenue"].sum()
plt.plot(month_revenue.index,month_revenue.values,marker="*")
plt.title("month wise revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()
city_sales=df.groupby("City")["Revenue"].sum()
plt.pie(city_sales.values,labels=city_sales.index,
        autopct="%1.0f%%",startangle=0,explode=(0,0.1,0)
        )
plt.title("city wise revenue")
plt.show()
plt.hist(df["Quantity"])
plt.title("Quantity distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.show()

