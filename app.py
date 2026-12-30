import streamlit as st
import joblib
import pandas as pd

# set the tab title
st.set_page_config(page_title="Bank Marketing Subscription Prediction")

# Set the page title
st.title("Bank Marketing Subscription Prediction")
# Set header
st.subheader("By Shivani Singh")

# Load the pipeline (data cleaning, preprocessing) and model
pre = joblib.load("Bank_pipeline.joblib")
model = joblib.load("Bank_XGBoost_model.joblib")

# Create input fields for Bank Marketing Prediction

Age = st.number_input("Age", min_value=18, max_value=100, value=35)
Job = st.selectbox("Job", [
    "admin.", "blue-collar", "entrepreneur", "housemaid",
    "management", "retired", "self-employed", "services",
    "student", "technician", "unemployed", "unknown"
])
Marital = st.selectbox("Marital Status", [
    "married", "single", "divorced"
])
Education = st.selectbox("Education", [
    "primary", "secondary", "tertiary", "unknown"
])
Default = st.selectbox("Has Credit in Default?", ["no", "yes"])
Balance = st.number_input("Account Balance", value=0)
Housing = st.selectbox("Housing Loan?", ["no", "yes"])
Loan = st.selectbox("Personal Loan?", ["no", "yes"])
Contact = st.selectbox("Contact Type", [
    "cellular", "telephone", "unknown"
])
Day = st.number_input("Last Contact Day", min_value=1, max_value=31, value=15)
Month = st.selectbox("Last Contact Month", [
    "jan", "feb", "mar", "apr", "may", "jun",
    "jul", "aug", "sep", "oct", "nov", "dec"
])
Campaign = st.number_input("Contacts During This Campaign", min_value=1, value=1)
Pdays = st.number_input("Days Since Previous Contact", min_value=-1, value=-1)
Previous = st.number_input("Previous Contacts", min_value=0, value=0)
Poutcome = st.selectbox("Previous Campaign Outcome", [
    "unknown", "failure", "other", "success"
])
# Include a button. After providing all the inputs, user will click on the button. The button should provide the necessary predictions
submit = st.button("Predict Subscribtion")

if submit:
    data = {
        'age': [Age],
        'job': [Job],
        'marital': [Marital],
        'education': [Education],
        'default': [Default],
        'balance': [Balance],
        'housing': [Housing],
        'loan': [Loan],
        'contact': [Contact],
        'day': [Day],
        'month': [Month],
        'campaign': [Campaign],
        'pdays': [Pdays],
        'previous': [Previous],
        'poutcome': [Poutcome]
    }
    # Convert input data into a DataFrame
    xnew = pd.DataFrame(data)

    # Apply preprocessing using the saved pipeline
    xnew_pre = pre.transform(xnew)

    # Predict subscription
    preds = model.predict(xnew_pre)

    if preds[0] == 1:
        st.success("The customer is likely to subscribe to a term deposit.")
    else:
        st.info("The customer is unlikely to subscribe to a term deposit.")
    st.subheader(op)
