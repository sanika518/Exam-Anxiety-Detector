import streamlit as st

st.title("Exam Anxiety Detector")

text = st.text_input("Enter your sentence")

if st.button("Predict"):
    if "nervous" in text or "anxious" in text:
        st.write("Prediction: Anxiety")
    else:
        st.write("Prediction: No Anxiety")