import os
import pandas as pd
import pickle

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("data/dataset_intent.csv")

X = df["text"]
y = df["intent"]

# Split data (AMAN)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("clf", MultinomialNB())
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Akurasi Model: {accuracy:.2f}")

# Save model
os.makedirs("model", exist_ok=True)

with open("model/intent_model.pkl", "wb") as f:
    pickle.dump(pipeline, f)
