import pandas as pd
df=pd.read_csv("06_Data_Cleaning/data/raw/Sleep_h&l_dataset.csv")

print("Original DataFrame:")
print(df.head())

#cleaning missing values
df=df.dropna()
print("\nAfter removing missing values:")
print(df.head())

#removing duplicates
df=df.drop_duplicates()
print("\nAfter removing duplicates:")
print(df.head())
df.to_csv("06_Data_Cleaning/data/processed/Cleaned_Sleep_h&l_dataset.csv", index=False)
print(df.head())