import pandas as pd

df = pd.read_csv("data/customer_support_tickets.csv")

print("Ticket Categories:")
print(df["Ticket Type"].value_counts())

print("\nTicket Priorities:")
print(df["Ticket Priority"].value_counts())
