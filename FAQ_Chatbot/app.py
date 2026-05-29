import streamlit as st
import pandas as pd
import string

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("faq.csv")

questions = data["Question"].tolist()
answers = data["Answer"].tolist()

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

cleaned_questions = [clean_text(q) for q in questions]

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(cleaned_questions)

# Streamlit UI
st.title("FAQ Chatbot")

user_question = st.text_input("Ask your question:")

if user_question:

    cleaned_user_question = clean_text(user_question)

    user_vector = vectorizer.transform([cleaned_user_question])

    similarity = cosine_similarity(user_vector, question_vectors)

    best_match_index = similarity.argmax()

    best_score = similarity[0][best_match_index]

    # Confidence threshold
    if best_score > 0.3:
        st.success(answers[best_match_index])
    else:
        st.warning("Sorry, I could not understand your question.")