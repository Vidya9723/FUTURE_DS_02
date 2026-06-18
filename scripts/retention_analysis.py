import pandas as pd

df = pd.read_csv("../data/cleaned/customer_churn_cleaned.csv")

retained = len(df[df["Churn"] == "No"])

retention_rate = (retained / len(df)) * 100

print(f"Retention Rate: {retention_rate:.2f}%")

tenure_avg = df["tenure"].mean()
print(f"Average Customer Tenure: {tenure_avg:.2f} months")