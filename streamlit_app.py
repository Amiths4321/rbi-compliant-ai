import streamlit as st
import requests

st.title("🏦 RBI-Compliant AI Loan System")

income = st.number_input("Income", step=1, format="%d")
credit = st.number_input("Credit Score", step=1, format="%d")
loan = st.number_input("Loan Amount", step=1, format="%d")

if st.button("Check Loan"):

    res = requests.post("http://localhost:8000/loan", json={
        "income": income,
        "credit": credit,
        "loan": loan
    })

    st.write(res.json())