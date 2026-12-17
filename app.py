import re
import streamlit as st
import joblib
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('stopwords', quiet=True)

model = joblib.load('spam_model.pkl')
tfidf = joblib.load('tfidf_vectorizer.pkl')

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = re.sub('[^a-zA-Z]', ' ', str(text)).lower()
    tokens = text.split()
    cleaned = [ps.stem(word) for word in tokens if word not in stop_words]
    return ' '.join(cleaned)

st.set_page_config(page_title="SMS Spam Detector", page_icon="📩")
st.title("📩 Intelligent SMS Spam Detection System")
st.write("Paste an SMS message below to classify it as **Ham (Legitimate)** or **Spam**.")

user_input = st.text_area("Enter SMS message:", height=120, placeholder="e.g. Congratulations! You've won a free prize...")

if st.button("Analyze Message"):
    if not user_input.strip():
        st.warning("Please enter a message first.")
    else:
        cleaned = preprocess_text(user_input)
        vectorized = tfidf.transform([cleaned])
        prediction = model.predict(vectorized)[0]

        if prediction == 1:
            st.error("🚨 **SPAM:** This message looks like spam or a scam.")
        else:
            st.success("✅ **HAM:** This message appears to be legitimate.")