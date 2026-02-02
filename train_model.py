import pandas as pd
import re
import pickle
import nltk
nltk.download("stopwords")

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load data
df = pd.read_csv("data.csv")

# Convert ratings to sentiment
# Remove neutral reviews (rating = 3)
df = df[df["Ratings"] != 3]

# 4,5 -> Positive(1)   1,2 -> Negative(0)
df["sentiment"] = df["Ratings"].apply(lambda x: 1 if x >= 4 else 0)

# Text cleaning
stop_words = set(stopwords.words("english"))

def clean(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

df["clean_review"] = df["Review text"].apply(clean)

# Convert text to numbers using TF-IDF
tfidf = TfidfVectorizer(max_features=5000)
X = tfidf.fit_transform(df["clean_review"])
y = df["sentiment"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# Save model and vectorizer
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(tfidf, open("tfidf.pkl", "wb"))

print("✅ Model trained and saved successfully!")