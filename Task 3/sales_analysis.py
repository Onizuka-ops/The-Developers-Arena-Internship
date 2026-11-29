import pandas as pd


df = pd.read_csv("sales_data.csv") #Loading the dataset

print("INITIAL DATASET")
print(df.head()) # prints the first 5 rows

print("\nDataset Information:")
print(df.info()) ## prints the data type of each column and non null values


original_rows = len(df) ## storing the total number of rows before removing the duplicates and missing values if any
missing_before = df.isna().sum().sum()
duplicates_before = df.duplicated().sum()


# Removing rows where essential information is missing
df.dropna(subset=["Date", "Quantity", "Price"], inplace=True)

# Removing duplicate records
df.drop_duplicates(inplace=True)

# Replacing NaN values in categorical columns with unknown
df["Product"] = df["Product"].fillna("Unknown")
df["Region"] = df["Region"].fillna("Unknown")
df["Customer_ID"] = df["Customer_ID"].fillna("Unknown")

# Removing rows where quantity OR price is negative
df = df[(df["Quantity"] >= 0) & (df["Price"] >= 0)]


print("DATA CLEANING COMPLETED")
print("Remaining missing values:")
print(df.isna().sum())
print("Rows left after preprocessing")
print(len(df)) ## Gives the total number of rows left after preprocessing


total_revenue = df["Total_Sales"].sum() ## Total revenue


total_quantity = df["Quantity"].sum() ## total number of products sold


average_sales = df["Total_Sales"].mean() ## average sale per day


maximum_sale = df["Total_Sales"].max() ## Highest sale on a particular day 
minimum_sale = df["Total_Sales"].min() ## Lowest sale on a particular day


best_selling_product = df["Product"].value_counts().idxmax() ## Most sold product 

# Displaying the results
print("\nSALES ANALYSIS RESULTS")
print(f"Total Revenue: Rs.{total_revenue:,.2f}")
print(f"Total Quantity Sold: {total_quantity}")
print(f"Average Transaction Value: Rs. {average_sales:,.2f}")
print(f"Maximum Sale: Rs.{maximum_sale:,.2f}")
print(f"Minimum Sale: Rs.{minimum_sale:,.2f}")
print(f"Best Selling Product: {best_selling_product}")



print("FINAL DATASET")
print(df.head())
