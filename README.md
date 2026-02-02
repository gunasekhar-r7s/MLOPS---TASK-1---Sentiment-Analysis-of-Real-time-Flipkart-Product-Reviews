📊 Sentiment Analysis of Real-time Flipkart Product Reviews

This project performs sentiment analysis on Flipkart product reviews using Machine Learning and deploys the trained model as a web application using Flask on AWS EC2.  
It classifies customer reviews as Positive or Negative to understand customer satisfaction and pain points. 

🔍 Project Objective

To analyze customer feedback from Flipkart and:

Predict whether a review is Positive or Negative

Identify dissatisfaction trends

Provide a real-time sentiment prediction web app

📁 Dataset

The dataset contains 8,518 real Flipkart reviews of the product:

Yonex Mavis 350 Nylon Shuttle

Each record includes:

Reviewer Name

Review Title

Review Text

Rating

Location

Upvotes & Downvotes

Date

⚙️ Technologies Used         
Category	Tools       
Language	Python       
Libraries	Pandas, Scikit-Learn, NLTK        
NLP	TF-IDF, Stopwords, Lemmatization        
ML Model	Logistic Regression         
Web App	Flask        
Deployment	AWS EC2      
Version Control	GitHub   
🧠 Machine Learning Workflow     

Data Loading & Exploration

Text Cleaning

Remove punctuation

Lowercasing

Stopword removal

Text Vectorization

TF-IDF Vectorizer

Model Training

Logistic Regression

Model Evaluation

F1-Score

Model Saving

model.pkl

tfidf.pkl

Web Application

Cloud Deployment

🗂 Project Structure
Sentiment Analysis of Real-time Flipkart Product Reviews
│
├── app.py                # Flask app
├── train_model.py        # Model training script
├── data.csv              # Flipkart reviews
├── model.pkl             # Trained ML model
├── tfidf.pkl             # TF-IDF vectorizer
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md

🚀 How to Run Locally
1️⃣ Install dependencies
pip install flask pandas scikit-learn joblib nltk

2️⃣ Download NLTK stopwords

>>> import nltk
>>> nltk.download('stopwords')

3️⃣ Train the model
python train_model.py

4️⃣ Run the Flask app
python app.py


Open in browser:

http://127.0.0.1:5000

🌐 Live Deployment (AWS)

The application is deployed on AWS EC2 and runs continuously using Flask.   
http://13.60.22.48:5000

Users can:

Enter any review

Get instant Positive / Negative sentiment

🧪 Example Input
"The product quality is very poor and it broke in two days."


Output:

Negative Review

📈 Why this Project is Important

Real-world data

Machine Learning

Natural Language Processing

Cloud deployment

Production-ready system

This is not just a model — it is a complete end-to-end ML application.

👨‍💻 Author

Gunasekhar
