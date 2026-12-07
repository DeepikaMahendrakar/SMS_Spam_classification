import joblib
from preprocess import preprocess_text

# Load saved model and vectorizer
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Prediction function
def predict_message(message):

    clean_message = preprocess_text(message)

    features = vectorizer.transform([clean_message])

    probability = model.predict_proba(features)[0][1]

    prediction = int(probability >= 0.3)

    return prediction, probability