#  CodeAlpha FAQ Chatbot

##  Project Overview

This project is an AI-powered FAQ Chatbot developed using Python, Streamlit, and Natural Language Processing (NLP).

The chatbot answers user questions by finding the most similar question from a predefined FAQ dataset using TF-IDF Vectorization and Cosine Similarity.

This project was developed as part of the CodeAlpha Artificial Intelligence Internship.

##  Features

* Interactive chatbot interface
* FAQ-based question answering
* NLP text processing
* TF-IDF vectorization
* Cosine similarity matching
* Fast and accurate responses

##  Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* NLTK

##  Project Structure

CodeAlpha_FAQChatbot/

├── app.py

├── faq.csv

├── requirements.txt

└── README.md

##  Installation

Install dependencies:

pip install -r requirements.txt

Run the application:

python -m streamlit run app.py

##  How It Works

1. User enters a question.
2. The chatbot processes the text.
3. TF-IDF converts text into numerical vectors.
4. Cosine Similarity finds the closest matching FAQ.
5. The chatbot displays the corresponding answer.

##  Developer

Rakesh Chiluveru

B.Tech – Artificial Intelligence & Machine Learning

CodeAlpha AI Internship

##  License

This project is created for educational and internship purposes.
