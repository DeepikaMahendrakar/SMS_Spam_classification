import streamlit as st
from model_utils import predict_message

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

# Application title
st.title("📩 SMS Spam Detection")
st.write("Enter an SMS message to check whether it is Spam or Ham.")

# Message input
message = st.text_area("Enter your message:")

# Prediction button
if st.button("Check Message"):

    if not message.strip():
        st.warning("Please enter a message.")

    else:
        prediction, probability = predict_message(message)

        if prediction == 1:
            st.error("🚨 Spam Message Detected!")
        else:
            st.success("✅ Ham – Legitimate Message")

        st.write(f"Spam Probability: {probability:.2%}")