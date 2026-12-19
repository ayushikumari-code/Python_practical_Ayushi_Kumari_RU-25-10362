# Name: Ayushi Kumari
# ERP: RU-25-10326
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

raw = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    "Date": pd.date_range("2026-11-01", periods=15, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North",
               "East", "South", "West", "North", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                 "Clothing", np.nan, "Grocery", "Clothing", "Electronics", "Grocery", "Electronics", "Clothing"],
    "Product": ["Laptop", "Jacket", "Rice", "Phone", "Shirt", "Wheat", "Tablet", "Jeans", "Oil", "Sugar",
                "Saree", "Camera", "Pulses", "Monitor", "Kurta"],
    "Units_Sold": [5, 12, 40, 8, np.nan, 55, 6, 15, 30, 45, 10, 4, np.nan, 7, 18],
    "Unit_Price": [55000, 2500, 60, 30000, 1200, np.nan, 22000, 1800, 150, 45, 3500, 40000, 110, np.nan, 900],
})
raw = pd.concat([raw, raw.iloc[[2, 7]]], ignore_index=True) 

print("RAW DATA (", len(raw), "rows )\n", raw, "\n")
print("Missing values per column:\n", raw.isna().sum(), "\n")
print("Duplicate rows:", raw.duplicated().sum())

df = raw.drop_duplicates().reset_index(drop=True)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())       
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])       
print("\nAfter cleaning:", df.shape, "| Missing left:", int(df.isna().sum().sum()))

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nHigh-value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Region", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):\n", df.iloc[:3, :4])
print("\nNorth region Electronics (loc):\n", df.loc[(df["Region"] == "North") & (df["Category"] == "Electronics")])

print("\nSales by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nSales by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nUnits by Region & Category:\n",
      df.groupby(["Region", "Category"]).agg(Units=("Units_Sold", "sum"), Orders=("Order_ID", "count")))

print("\nDescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")


'''OUTPUT

RAW DATA ( 17 rows )
     Order_ID       Date Region     Category  Product  Units_Sold  Unit_Price
0        101 2026-11-01  North  Electronics   Laptop         5.0     55000.0
1        102 2026-11-04  South     Clothing   Jacket        12.0      2500.0
2        103 2026-11-07   East      Grocery     Rice        40.0        60.0
3        104 2026-11-10   West  Electronics    Phone         8.0     30000.0
4        105 2026-11-13  North     Clothing    Shirt         NaN      1200.0
5        106 2026-11-16    NaN      Grocery    Wheat        55.0         NaN
6        107 2026-11-19   East  Electronics   Tablet         6.0     22000.0
7        108 2026-11-22   West     Clothing    Jeans        15.0      1800.0
8        109 2026-11-25  South          NaN      Oil        30.0       150.0
9        110 2026-11-28  North      Grocery    Sugar        45.0        45.0
10       111 2026-12-01   East     Clothing    Saree        10.0      3500.0
11       112 2026-12-04  South  Electronics   Camera         4.0     40000.0
12       113 2026-12-07   West      Grocery   Pulses         NaN       110.0
13       114 2026-12-10  North  Electronics  Monitor         7.0         NaN
14       115 2026-12-13   East     Clothing    Kurta        18.0       900.0
15       103 2026-11-07   East      Grocery     Rice        40.0        60.0
16       108 2026-11-22   West     Clothing    Jeans        15.0      1800.0 

Missing values per column:
 Order_ID      0
Date          0
Region        1
Category      1
Product       0
Units_Sold    2
Unit_Price    2
dtype: int64 

Duplicate rows: 2

After cleaning: (15, 7) | Missing left: 0

High-value orders (loc, Total_Sales > 100000):
    Order_ID Product Region  Total_Sales
0        101  Laptop  North     275000.0
3        104   Phone   West     240000.0
6        107  Tablet   East     132000.0
11       112  Camera  South     160000.0

First 3 rows, first 4 columns (iloc):
    Order_ID       Date Region     Category
0       101 2026-11-01  North  Electronics
1       102 2026-11-04  South     Clothing
2       103 2026-11-07   East      Grocery

North region Electronics (loc):
     Order_ID       Date Region     Category  Product  Units_Sold  Unit_Price  Total_Sales
0        101 2026-11-01  North  Electronics   Laptop         5.0     55000.0     275000.0
13       114 2026-12-10  North  Electronics  Monitor         7.0      1800.0      12600.0

Sales by Region:
              sum      mean  count
Region                           
East    284600.0  56920.00      5
North   304025.0  76006.25      4
South   194500.0  64833.33      3
West    268320.0  89440.00      3

Sales by Category:
                   sum       mean  count
Category                               
Clothing     127100.0   21183.33      6
Electronics  819600.0  163920.00      5
Grocery      104745.0   26186.25      4

Units by Region & Category:
                     Units  Orders
Region Category                  
East   Clothing      28.0       2
       Electronics    6.0       1
       Grocery       95.0       2
North  Clothing      12.0       1
       Electronics   12.0       2
       Grocery       45.0       1
South  Clothing      42.0       2
       Electronics    4.0       1
West   Clothing      15.0       1
       Electronics    8.0       1
       Grocery       12.0       1

Describe():
        Units_Sold  Unit_Price  Total_Sales
count       15.00       15.00        15.00
mean        18.60    10724.33     70096.33
std         16.11    17554.69     90971.73
min          4.00       45.00      1320.00
25%          7.50      525.00      8550.00
50%         12.00     1800.00     27000.00
75%         24.00    12750.00    115500.00
max         55.00    55000.00    275000.00

Saved cleaned data to cleaned_sales.csv
'''