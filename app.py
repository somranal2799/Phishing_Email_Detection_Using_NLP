import streamlit as st
import pickle

st.set_page_config(page_title="Phishing Email Detector", layout="centered")

# Load files
with open("phishing_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

st.title("📧 Phishing Email Detection")
st.write("Paste an email message to check whether it is **Phishing** or **Safe**.")

email = st.text_area("Email Content", height=200)

if st.button("Detect"):
    if email.strip() == "":
        st.warning("Please enter email content")
    else:
        email_vec = vectorizer.transform([email])
        prediction = model.predict(email_vec)[0]
        prob = model.predict_proba(email_vec).max()

        if prediction == 1:
            st.error(f"🚨 Phishing Email ({prob:.2%} confidence)")
        else:
            st.success(f"✅ Safe Email ({prob:.2%} confidence)")
