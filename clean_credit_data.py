import pandas as pd
#Load raw data
df = pd.read_csv('data/raw/CC General.csv')

#Standardize column headers (lowercase, remove spaces/special characters)
df.columns = df.columns.str.lower().str.replace(' ', '_')

#Handle missing value algorithmically
#Credit limit and minimum payments have missing values: input with median to avoid skewing risk midels
df['credit_limit'] = df['credit_limit'].fillna(df['credit_limit'].median())

#Enforce primary key integrity (remove exact duplicate IDs)
df.drop_duplicates(subset=['cust_id'], inplace=True)

#Export prodcution_ready data
df.to_csv('data/clean/cleaned_credit_data.csv', index=False)
print(f"Cleaned {len(df)} rows. Pepeline successful.")