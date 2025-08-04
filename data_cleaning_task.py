import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("D:\Course\Project Elevate\mall_customers_for_practice_with_duplicates (1).csv")

print(" \n       This Is Before Cleaning      \n\n",df)
#Step 2: Check for missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

# Step 3: Remove Duplicate Rows
df.drop_duplicates(inplace=True)

# Step 4: Convert The Text Into Standardize Text.
df["Gender"] = df["Gender"].str.strip().str.lower()

# Step 5: Convert Date Formats To Consistent Type (dd-mm-yyyy).
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "-")

# Step 6: Check And Fix Data Type.
df["age"] = df["age"].astype(int)
df["annual-income(-k$)"] = df["annual-income-(k$)"].astype(int)
df["spending-score-(1-100)"] = df["spending-score-(1-100)"].astype(int)
print(df)


