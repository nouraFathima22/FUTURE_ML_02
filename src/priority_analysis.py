import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/processed_tickets.csv")

os.makedirs("outputs", exist_ok=True)

df["Ticket Priority"].value_counts().plot(
    kind="bar", title="Ticket Priority Distribution"
)
plt.xlabel("Priority")
plt.ylabel("Number of Tickets")
plt.tight_layout()
plt.savefig("outputs/priority_distribution.png")
plt.close()

df["Ticket Type"].value_counts().plot(
    kind="bar", title="Ticket Category Distribution"
)
plt.xlabel("Category")
plt.ylabel("Number of Tickets")
plt.tight_layout()
plt.savefig("outputs/category_distribution.png")
plt.close()

print("Analysis charts saved in outputs folder.")