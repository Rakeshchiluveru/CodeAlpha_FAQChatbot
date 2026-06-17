import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖"
)

st.title("🤖 FAQ Chatbot")
st.write("Ask a question and get an answer instantly.")

# Load FAQ data
faq_data = pd.read_csv("faq.csv")

questions = faq_data["Question"]
answers = faq_data["Answer"]

# Convert text to vectors
vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(questions)

user_question = st.text_input("Enter your question")

if st.button("Ask"):

    if user_question.strip():

        user_vector = vectorizer.transform([user_question])

        similarity = cosine_similarity(
            user_vector,
            question_vectors
        )

        best_match = similarity.argmax()

        st.success(
            answers.iloc[best_match]
        )

    else:
        st.warning(
            "Please enter a question."
        )