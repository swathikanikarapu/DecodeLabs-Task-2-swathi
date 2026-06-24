import pandas as pd
#Load Dataset
df = pd.read_excel("Cleaned_Dataset(2).xlsx")
#DATASET OVERVIEW
print("=" * 70)
print("WEEK 2 EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 70)
print("\nDATASET OVERVIEW")
print("-" * 70)
print(f"Total Rows      :{df.shape[0]}")
print(f"Total Columns:{df.shape[1]}")
#BASIC STATISTICS
print("\nBASIC STATISTICS")
print("-" * 70)
print(df.describe())
#MISSING VALUE ANALYSIS
print("\nMISIING VALUES ANALYSIS")
print("-" * 70)
print(df.isnull().sum())
#DUPLICATE RECORDS ANALYSIS
print("\nDUPLICATE RECORDS ANALYSIS")
print("-" * 70)
print("Duplicate Rows:", df.duplicated().sum())
#PRODUCT ANALYSIS
print("\nPRODUCT ANALYSIS")
print("-" * 70)
print(df["Product"].value_counts())
#PAYMENT METHOD ANALYSIS
print("\nPAYMENT METHOD ANALYSIS")
print("-" * 70)
print(df["PaymentMethod"].value_counts())
#ORDER STATUS ANALYSIS
print("\nORDER STATUS ANALYSIS")
print("-" * 70)
print(df["OrderStatus"].value_counts())
#REVENUE ANALYSIS
print("\nREVENUE ANALYSIS")
print("-" * 70)
total_revenue=df["TotalPrice"].sum()
average_order_value=df["TotalPrice"].mean()
highest_order=df["TotalPrice"].max()
lowest_order=df["TotalPrice"].min()
print(f"Total Revenue                   :{round(total_revenue, 2)}")
print(f"Average Order Value             :{round(average_order_value, 2)}")
print(f"Highest Order Value             :{round(highest_order, 2)}")
print(f"Lowest Order Value              :{round(lowest_order, 2)}") 
#OUTLIER ANALYSIS
print("\nOUTLIER ANALYSIS")
print("-" * 70)
Q1=df["TotalPrice"].quantile(0.25)
Q3=df["TotalPrice"].quantile(0.75)
IQR=Q3 - Q1
lower_bound=Q1 -(1.5 * IQR)
upper_bound=Q3 + (1.5 * IQR)
outliers=df[
    (df["TotalPrice"] < lower_bound) |
    (df["TotalPrice"] > upper_bound)
]
print("Number of outliers:",len(outliers))
#KEY OBSERVATIONS
print("\nKEY OBSERVATIONS")
print("-" * 70)
print(f"1. Dataset contains {df.shape[0]} records and {df.shape[1]} columns.")
print("2. No missing values were found in the cleaned dataset.")
print("3. No duplicate records were found.")
print(
    f"4. Most Sold Product: "
    f"{df['Product'].value_counts().idxmax()}"
)
print(
    f"5. Most Preferred Payment Method: "
    f"{df['PaymentMethod'].value_counts().idxmax()}"
)
print(
    f"6. Most Common Order status: "
    f"{df['OrderStatus'].value_counts().idxmax()}"
)
print(
    f"7. Total Revenue Generated: "
    f"{round(total_revenue, 2)}"
)
