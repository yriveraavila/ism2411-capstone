import pandas as pd
import matplotlib.pyplot as plt


# ISM2411 Capstone - Retail Store Sales
# Author: Yarian Rivera-Avila
# Business Management

"""

ISSUES FOUND IN DATASET:

There are a large amount of issues found upon initial inspection of the dataset. The following are dates being
incorrectly formatted, missing values, and duplicate rows. One example is Order Date is stored a string rather
than an actual date format. Another example is the presence of missing values in the Customer ID column, which is
a critical piece of information for the dataset. Additionally, there are duplicate rows that need to be removed to 
ensure accurate analysis. 

"""

# 1.

df = pd.read_csv("data/capstone_retail.csv")

print("Dataset Shape:")
print(df.shape)

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDescriptive Statistics:")
print(df.describe())

# 2.
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUpdated Column Names:")
print(df.columns)

df = df.dropna(subset=["order_date"])

df["region"] = df["region"].fillna("Unknown")

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].median()
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nShape After Handling Missing Values:")
print(df.shape)

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce", format="mixed")

print("\nInvalid Dates:")
print(df["order_date"].isna().sum())

print("\nOrder Date Data Type:")
print(df["order_date"].dtype)

df = df.dropna(subset=["order_date"])

print("\nShape After Removing Invalid Dates:")
print(df.shape)

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

print("\nUnit Price Data Type:")
print(df["unit_price"].dtype)

print("\nFirst Five Unit Prices:")
print(df["unit_price"].head())

df["product_category"] = ( df["product_category"].str.strip().str.title())

print("\nProduct Categories Before Fixing Typos:")
print(df["product_category"].value_counts())

df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

print("\nProduct Categories After Fixing Typos:")
print(df["product_category"].value_counts())

print("\nNumber of Duplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nShape After Removing Duplicates:")
print(df.shape)

print("\nRows With Quantity of 9999:")
print((df["quantity_sold"] == 9999).sum())

df = df[df["quantity_sold"] != 9999]

df["quantity_sold"] = df["quantity_sold"].astype(int)

print("\nQuantity Sold After Cleaning:")
print(df["quantity_sold"].describe())

print("\nShape After Removing Outliers:")
print(df.shape)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\nFirst Five Revenue Values:")
print(df["revenue"].head())

print("\nRevenue Descriptive Statistics:")
print(df["revenue"].describe())

print("\nUpdated Dataset Shape:")
print(df.shape)

print("\nCLEANED DATASET SUMMARY:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nTotal Revenue:")
print(df["revenue"].sum().round(2))

print("\nTotal Quantity Sold:")
print(df["quantity_sold"].sum())

# Business Questions:
# 1. Which customer segement is responsible for the highest number of products purchased?

customer_sales = df.groupby("customer_segment")["quantity_sold"].sum()

print("\nTotal Products Purchased by Customer Segment:")
print(customer_sales.sort_values(ascending=False))


# 2. What category of products when sold, generate the highest revenue?

category_revenue = df.groupby("product_category")["revenue"].sum()

print("\nTotal Revenue by Product Category:")
print(category_revenue.sort_values(ascending=False))


# 3. What was the difference in  sales, throughout the period of the entire year?
 
df["month"] = df["order_date"].dt.month_name()

monthly_sales = df.groupby("month")["revenue"].sum()

print("\nTotal Revenue by Month:")
print(monthly_sales)

# Chart 1:

customer_sales.sort_values(ascending=False).plot(kind="bar")

plt.title("Products Purchased by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Quantity of Products Purchased")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/chart1_customer_segment.png")
plt.show()
plt.close()

# Chart 2: 

category_revenue.sort_values(ascending=False).plot(kind="bar")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/chart2_product_revenue.png")
plt.show()
plt.close()

#Chart 3:

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue Throughout 2025")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/chart3_monthly_revenue.png")
plt.show()
plt.close()