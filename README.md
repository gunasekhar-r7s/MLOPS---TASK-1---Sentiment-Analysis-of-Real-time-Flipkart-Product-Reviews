# Flipkart Sentiment Analysis using Machine Learning

This project performs sentiment analysis on real-time Flipkart product reviews. The goal is to classify customer reviews as **Positive** or **Negative** using Machine Learning and Natural Language Processing (NLP).

The project uses reviews of the product **YONEX MAVIS 350 Nylon Shuttle** scraped from Flipkart.

---

## 📌 Project Objectives
- Analyze customer feedback from Flipkart.
- Classify reviews into Positive or Negative.
- Understand customer satisfaction and dissatisfaction.
- Build a web app for real-time sentiment prediction.

---

## 📂 Dataset
The dataset contains thousands of Flipkart product reviews with:
- Reviewer Name  
- Review Title  
- Review Text  
- Ratings  
- Up Votes & Down Votes  
- Place of Review  

Ratings were converted into sentiment:
- 4,5 → Positive  
- 1,2 → Negative  
- 3 → Neutral (removed)

---

## ⚙️ Technologies Used
- Python  
- Pandas & NumPy  
- NLTK  
- Scikit-learn  
- TF-IDF Vectorizer  
- Logistic Regression  
- Flask (Web App)  
- HTML & CSS  
- GitHub  

---

## 🔍 Workflow
1. Load Flipkart review data  
2. Clean and preprocess text  
3. Convert text into numeric features using TF-IDF  
4. Train Machine Learning model  
5. Evaluate using F1-score  
6. Build Flask web application  
7. Predict sentiment in real-time  

---

## 🚀 How to Run the Project

### Step 1 – Install required libraries

pip install pandas numpy nltk scikit-learn flask

### Step 2 – Train the model

python train_model.py

This creates:
- `model.pkl`
- `tfidf.pkl`

### Step 3 – Run the web app

python app.py

Open browser:    
http://127.0.0.1:5000/  


Enter a review and get sentiment.

---

## 🎯 Output
The web app shows:
- 😊 Positive Review  
- 😡 Negative Review  

based on the user input.

---

## 📎 Future Enhancements
- Use Deep Learning (LSTM / BERT)
- Add product-wise sentiment analysis
- Deploy on AWS

---

## 👤 Author
**Gunasekhar** 

---

## ⭐ If you like this project, give it a star!

