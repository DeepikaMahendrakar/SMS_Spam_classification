# 📩 SMS Spam Classification using Machine Learning

## 📌 Project Overview

This project focuses on classifying SMS messages as **Spam** or **Ham (Legitimate)** using Machine Learning.

A Logistic Regression model is trained and optimized to identify spam messages accurately. The application provides an interactive interface using Streamlit, allowing users to enter SMS messages and receive instant predictions.

## 🎯 Project Objectives

- Classify SMS messages as Spam or Ham.
- Perform text preprocessing and feature extraction.
- Handle class imbalance.
- Optimize Logistic Regression using GridSearchCV.
- Improve spam detection using probability threshold tuning.
- Deploy the model through a Streamlit application.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Google Colab
- Cloudflare Tunnel

## ⚙️ Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Text Preprocessing
   - Lowercase conversion
   - Special character removal
   - Tokenization
   - Stopword removal
   - Stemming
4. Feature Extraction using Bag of Words (BoW)
5. Logistic Regression Model Building
6. Hyperparameter Optimization using GridSearchCV
7. Class Imbalance Handling
8. Probability Threshold Calibration
9. Model Evaluation

## 📊 Model Performance

**Final Model:** Logistic Regression

| Metric | Result |
|---|---:|
| Accuracy | 98.55% |
| Spam Precision | 96.8% |
| Spam Recall | 91.6% |
| Spam F1-Score | 94.1% |

### Confusion Matrix

| | Predicted Ham | Predicted Spam |
|---|---:|---:|
| Actual Ham | 899 | 4 |
| Actual Spam | 11 | 120 |

## 🚀 Application Features

- User-friendly Streamlit interface.
- Real-time SMS classification.
- Spam probability display.
- Separate predictions for Spam and Ham messages.

## 📁 Project Structure

```text
SMS-Spam-Classification/
│
├── app.py
├── model_utils.py
├── preprocess.py
├── spam_model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
├── spam_classification.ipynb
└── .gitignore
```

## ▶️ How to Run the Project Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app.py
```

## 📌 Key Learning Outcomes

- Understanding NLP text preprocessing techniques.
- Comparing different feature extraction methods.
- Applying Logistic Regression for text classification.
- Handling imbalanced datasets.
- Performing hyperparameter optimization.
- Evaluating models using precision, recall, F1-score and confusion matrix.
- Building and deploying a machine learning application.

## Streamlit URL:
https://sms-spam-detector-deepika.streamlit.app/

## 👩‍💻 Author

Deepika

Machine Learning | Python | NLP | Streamlit
