import pandas as pd

df = pd.read_csv("../data/cleaned/customer_churn_cleaned.csv")

total_customers = len(df)
churned = len(df[df["Churn"] == "Yes"])

churn_rate = (churned / total_customers) * 100

print(f"Total Customers: {total_customers}")
print(f"Churned Customers: {churned}")
print(f"Churn Rate: {churn_rate:.2f}%")