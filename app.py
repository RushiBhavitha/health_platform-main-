import streamlit as st
import requests

st.set_page_config(page_title="Digital Health Platform")
st.title("🩺 Digital Health Intelligence Platform")

age = st.slider("Age", 1, 100, 30)
bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=22.5)
bp = st.number_input("Blood Pressure", min_value=50.0, max_value=200.0, value=120.0)
glucose = st.number_input("Glucose Level", min_value=50.0, max_value=200.0, value=100.0)

if st.button("🧠 Analyze & Predict"):
    try:
        response = requests.post("http://localhost:8000/predict", json={
            "age": age,
            "bmi": bmi,
            "bp": bp,
            "glucose": glucose
        })
        result = response.json()
        st.success(f"🧠 Risk Score: {result['risk_score']:.2f}")
        st.info(f"💡 Recommendation: {result['recommendation']}")
    except Exception as e:
        st.error(f"⚠️ Error: {e}")
