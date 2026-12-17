import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
store={
    "Order_id":range(20,30),
    "Product":["laptop","mobile","tablet","headphone","charger",
               "headphone","charger","mobile","laptop","tablet"],
    "Category":["Electronics","Electronics","Electronics","Accessories","Accessories",
                "Accessories","Accessories","Electronics","Electronics","Electronics"],
    "Quantity":[5,3,2,5,3,2,5,3,2,1],
    "Price":[70000,25000,20000,1000,2000,1000,2000,25000,70000,20000],
    "Customer_rating":[4.5,3.5,4.1,3.1,4.6,3.9,4.8,4.5,3.5,4.1]       
    }
df=pd.DataFrame(store)
print(df)
df["sales"]=np.multiply(df["Quantity"],df["Price"])
print("\nTotal sales:",df["sales"].sum())
print("\nAverage sales:",np.mean(df["sales"]))
print("\nmaximum sales:",df["sales"].max())
print("\nminimum sales:",df["sales"].min())
print("\nmiddle sales value:",np.median(df["sales"]))
print("\nstandard deviation of sales:",df["sales"].std())
product_sales=df.groupby("Product").agg({"Quantity":"sum","sales":"sum"})
print("\nproduct sales:",product_sales)
print("Best selling product:",product_sales["sales"].idxmax())
rating=df.groupby("Product")["Customer_rating"].mean()
print("\nhighest rating product:",rating.idxmax())
print(rating.max())
category_sales=df.groupby("Category")["sales"].sum()
print("\ntop category:",category_sales.idxmax())
print(category_sales.max())
print("\nsales greater than 50,000:",df[df["sales"]>50000])
print("sort the by sales:",df.sort_values("sales",ascending=False).head(3))
plt.figure(figsize=(18,6))
plt.subplot(1,3,1)
plt.bar(df["Product"],df["sales"],color='green',width=0.5,edgecolor="black")
plt.title("PRODUCT VS TOTAL SALES")
plt.xlabel("product")
plt.ylabel("sales")
plt.grid(axis='y')
plt.subplot(1,3,2)
plt.hist(df["sales"],bins=5,color="orange",edgecolor="black")
plt.title("SALES DISTRIBUTION")
plt.xlabel("sales")
plt.ylabel("freuency")
plt.legend("sales distribution")
plt.grid(axis="y")
plt.subplot(1,3,3)
plt.scatter(df["Customer_rating"],df["sales"],marker="o",color="red",s=200)
plt.title("RATING VS SALES")
plt.xlabel("rating")
plt.ylabel("sales")
plt.legend("rating vs sales")
plt.grid()
plt.tight_layout()
plt.show()


