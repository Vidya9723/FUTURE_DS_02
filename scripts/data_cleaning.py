import pandas as pd

df = pd.read_csv("../data/raw/customer_churn.csv")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna(method="ffill")

# Save cleaned data
df.to_csv("../data/cleaned/customer_churn_cleaned.csv", index=False)

print("Data cleaned successfully!")