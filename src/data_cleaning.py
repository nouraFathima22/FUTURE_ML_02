import pandas as pd

df = pd.read_csv("data/customer_support_tickets.csv")

df = df.drop_duplicates()

df["Ticket Subject"] = df["Ticket Subject"].fillna("")
df["Ticket Description"] = df["Ticket Description"].fillna("")

df["Ticket Text"] = (
    df["Ticket Subject"].astype(str) + " " +
    df["Ticket Description"].astype(str)
).str.strip()

df = df[df["Ticket Text"] != ""]

df.to_csv("data/cleaned_tickets.csv", index=False)

print("Data cleaning completed.")
print("Final shape:", df.shape)
print("Missing ticket text:", df["Ticket Text"].isnull().sum())