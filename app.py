###############################################################
# Intelligent Spam Email Detection
# Streamlit Web Application
###############################################################

import streamlit as st
import pickle
import re
import string

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

###############################################################
# PAGE CONFIG
###############################################################

st.set_page_config(
    page_title="Spam Email Detector",
    page_icon="📧",
    layout="centered"
)

###############################################################
# LOAD MODEL
###############################################################

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

###############################################################
# NLP PREPROCESSING
###############################################################

ps = PorterStemmer()
stop_words = set(stopwords.words("english"))

def preprocess_text(text):

    text = str(text)

    text = text.lower()

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(r"\S+@\S+", "", text)

    text = re.sub(r"\d+", " ", text)

    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    text = re.sub(r"\s+", " ", text).strip()

    words = text.split()

    cleaned = []

    for word in words:

        if word not in stop_words:

            cleaned.append(ps.stem(word))

    return " ".join(cleaned)

###############################################################
# TITLE
###############################################################

st.title("📧 Intelligent Spam Email Detector")

st.write(
"""
This application predicts whether a message is **Spam** or **Ham**
using Natural Language Processing and Machine Learning.
"""
)

###############################################################
# USER INPUT
###############################################################

message = st.text_area(
    "Enter your SMS / Email",
    height=180
)

###############################################################
# PREDICTION
###############################################################

if st.button("Predict"):

    if message.strip() == "":

        st.warning("Please enter a message.")

    else:

        processed = preprocess_text(message)

        vector = vectorizer.transform([processed])

        prediction = model.predict(vector)[0]

        if prediction == 1:

            st.error("🚨 Spam Message")

        else:

            st.success("✅ Ham Message")

###############################################################
# SIDEBAR
###############################################################

st.sidebar.header("Project Details")

st.sidebar.write("Model : Best Performing ML Model")

st.sidebar.write("Vectorizer : TF-IDF")

st.sidebar.write("Language : Python")

st.sidebar.write("Framework : Streamlit")