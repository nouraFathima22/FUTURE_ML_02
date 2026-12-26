import pandas as pd
import joblib
from sklearn.metrics import confusion_matrix, classification_report

df = pd.read_csv("data/processed_tickets.csv")

priority_map = {
    "Critical": "High",
    "High": "High",
    "Medium": "Medium",
    "Low": "Low"
}

df["Priority Label"] = df["Ticket Priority"].map(priority_map)

model = joblib.load("outputs/priority_classifier.pkl")

predictions = model.predict(df["Processed Text"])

print("Priority Classification Report:")
print(classification_report(df["Priority Label"], predictions))

print("Confusion Matrix:")
print(confusion_matrix(df["Priority Label"], predictions))