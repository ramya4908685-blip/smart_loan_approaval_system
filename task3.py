import pandas as pd
# Read CSV File
df = pd.read_csv(r"C:\Users\acer\Downloads\archive\zomato.csv")
print("=== FIRST 5 ROW ===")
print(df.head())
print("\n=== LAST 5 ROW ===")
print(df.tail())
# Dataset Information
print("\n=== DATA INFO ===")
print(df.info())
# Statistical Summary
print("\n=== STATISTICAL SUMMARY ===")
print(df.describe())
#Mission Values
print("\n=== MISSING VALUES ===")
print(df.isnull())
#Handle Missing Values
if 'Aggregate rating' in df.columns:df['Aggregate rating']=df['Aggregate rating'].fillna(df['Aggregate rating'].mean())
# Duplicate Records
print("\n Duplicate Row:",df.duplicated().sum())
df.drop_duplicates(inplace=True)
# Remove Extra Spaces from column Names
df.columns = df.columns.str.strip()
# Remove Extra Spaces from String columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()
# Rename Columns
df.rename(columns={'Restaurant Name':'Restaurant_Name','Aggregate rating':'Rating'},inplace=True)
# Sort Data by Rating 
if 'Rating' in df.columns: df = df.sort_values(by='Rating',ascending=False)
print("\n=== CLEANED DATA ===")
print(df.head())
# Save Cleaned Dataset
df.to_csv("zomato_cleaned.csv",index=False)
print("\nDataset cleaned successfully!")
print("Saved as: zomato_cleaned.csv")

