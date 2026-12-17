# sms-spam-detector
# 📩 Intelligent SMS Spam Detection System

An end-to-end Natural Language Processing (NLP) and Machine Learning web application that classifies SMS text messages as either **Ham (Legitimate)** or **Spam** in real time.

## 🔗 Live Demo & Repository
* **Live Streamlit App:** `https://sms-spam-detector-cyhrwbpd6yndmkeabmkq4f.streamlit.app/`
* **GitHub Repository:** `https://github.com/Afizzypy/sms-spam-detector`

## 📌 Problem Statement
Spam and phishing SMS messages pose significant security and privacy risks. This project applies NLP techniques and supervised machine learning to automatically detect and filter spam messages from legitimate ones based on text patterns.

## 📊 Dataset Overview
* **Dataset:** SMS Spam Collection (`Spam_SMS.csv`)
* **Original Size:** 5,572 labeled messages (`ham` / `spam`)
* **After Cleaning:** 5,159 unique messages (415 duplicates removed)
* **Target Encoding:** `ham = 0`, `spam = 1`

## 🛠️ Methodology & NLP Pipeline
1. **Data Loading & Cleaning:** Loaded dataset with `latin-1` encoding, extracted label and message columns, and removed duplicate entries.
2. **Exploratory Data Analysis (EDA):** Visualized class distribution (`ham` vs `spam`) and message length distributions using Matplotlib and Seaborn.
3. **Text Preprocessing:**
   * Converted text to lowercase and removed punctuation/numbers using regular expressions (`re`).
   * Tokenized text into individual words.
   * Removed English stopwords using NLTK.
   * Applied stemming using NLTK's `PorterStemmer`.
4. **Feature Extraction:** Converted cleaned text into numerical vectors using **TF-IDF Vectorizer** (`max_features=3000`).
5. **Model Training & Comparison:** Trained and evaluated three classifiers on an 80/20 stratified train-test split:
   * **Multinomial Naive Bayes**
   * **Logistic Regression**
   * **Linear SVM (`LinearSVC`)**
6. **Evaluation:** Compared models using Accuracy, Precision, Recall, F1-Score, Confusion Matrices, and False Positive / False Negative analysis.
7. **Deployment:** Serialized the best-performing model (`spam_model.pkl`) and vectorizer (`tfidf_vectorizer.pkl`) with Joblib and built an interactive web interface using Streamlit.

## 📈 Model Comparison Results

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| Multinomial Naive Bayes | `0.9680` | `0.9897` | `0.7500` | `0.8533` |
| Logistic Regression | `0.9574` | `0.9667` | `0.6797` | `0.7982` |
| Linear SVM | `0.9806` | `0.9821` | `0.8594` | `0.9167` |

* **Best Performing Model:** `Linear SVM`
* **False Positives (Ham flagged as Spam):** `2`
* **False Negatives (Spam missed as Ham):** `18`

## 🧰 Tools & Technologies
* **Language:** Python
* **Data Handling & Analysis:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn
* **NLP & Machine Learning:** NLTK, Scikit-learn, Joblib
* **Web Framework:** Streamlit
* **Environment & Deployment:** Jupyter Notebook (Anaconda), GitHub, Streamlit Community Cloud

## 📂 Project Structure
```text
├── SMS_Spam_Detection.ipynb   # Full EDA, preprocessing, modeling & evaluation notebook
├── Spam_SMS.csv               # Labeled SMS spam dataset
├── app.py                     # Streamlit web application for real-time prediction
├── spam_model.pkl             # Saved best-performing ML model
├── tfidf_vectorizer.pkl       # Saved TF-IDF vectorizer
├── requirements.txt           # Python dependencies for deployment
└── README.md                  # Project documentation
