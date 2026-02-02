from flask import Flask, request, render_template
import pickle
import re
from nltk.corpus import stopwords

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))
tfidf = pickle.load(open("tfidf.pkl","rb"))
stop_words = set(stopwords.words("english"))

def clean(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

@app.route("/", methods=["GET","POST"])
def home():
    result = ""
    if request.method == "POST":
        review = request.form["review"]
        review = clean(review)
        vec = tfidf.transform([review])
        pred = model.predict(vec)[0]

        if pred == 1:
            result = "Positive"
        else:
            result = "Negative"

    return render_template("index.html", result=result)

app.run(debug=True)