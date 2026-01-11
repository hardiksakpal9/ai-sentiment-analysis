import streamlit as st
import requests

st.title("Customer Voice AI")
st.subheader("Real-time Sentiment Analysis")

user_input = st.text_area("Enter customer review here:", height=150)

if st.button("Analyze"):
    if user_input:
        try:
            response = requests.post("http://api:8000/predict", json={"text": user_input})
            data = response.json()
            
            st.write(f"**Sentiment:** {data['label']}")
            st.write(f"**Confidence:** {data['score']}")
            
        except Exception as e:
            st.error(f"Error connecting to API: {e}")
    else:
        st.warning("Please enter some text.")
        