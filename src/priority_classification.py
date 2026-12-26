import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

df = pd.read_csv("data/processed_tickets.csv")

priority_map = {
    "Critical": "High",
    "High": "High",
    "Medium": "Medium",
    "Low": "Low"
}

df["Priority Label"] = df["Ticket Priority"].map(priority_map)

X = df["Processed Text"]
y = df["Priority Label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=5000, ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Priority Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

os.makedirs("outputs", exist_ok=True)
joblib.dump(model, "outputs/priority_classifier.pkl")

print("Priority model saved.")