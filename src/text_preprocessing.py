import pandas as pd
import re

df = pd.read_csv("data/cleaned_tickets.csv")

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["Processed Text"] = df["Ticket Text"].apply(clean_text)

df.to_csv("data/processed_tickets.csv", index=False)

print("Text preprocessing completed.")
print("Final shape:", df.shape)
print("Sample:", df["Processed Text"].iloc[0])