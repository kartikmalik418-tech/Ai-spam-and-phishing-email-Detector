
import pandas as pd
import joblib

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "datasets" / "cleaned_emails.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "mail_sentry_model.pkl"

# Create model folder if needed
MODEL_DIR.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATASET_PATH)

# Check required columns
if not {"email_text", "label"}.issubset(df.columns):
    raise ValueError("Dataset must contain email_text and label columns.")

if len(df) < 4:
    raise ValueError("Not enough emails to train the demo model.")

# Prepare training data
X = df["email_text"].astype(str)
y = df["label"].astype(str)

# Build machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# Train model
print("Training MailSentry AI...")

model.fit(X, y)

# Save trained model
joblib.dump(model, MODEL_PATH)

print("\nTraining completed!")
print("Total training emails:", len(X))
print("Categories:", sorted(y.unique()))
print("Model saved at:", MODEL_PATH)
