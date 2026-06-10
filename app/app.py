import streamlit as st
import pandas as pd
import joblib

# Load saved files
model = joblib.load("model/churn_model.pkl")
feature_columns = joblib.load("model/feature_columns.pkl")

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title(" Telecom Customer Churn Prediction System")
st.markdown("Predict whether a telecom customer is likely to churn or not.")

st.header("Enter Customer Details")

# User inputs
gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])
tenure = st.slider("Tenure (Months)", 0, 72, 12)
phone_service = st.selectbox("Phone Service", ["Yes", "No"])
multiple_lines = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
online_backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
device_protection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
payment_method = st.selectbox("Payment Method", [
    "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
])
monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
total_charges = st.number_input("Total Charges", min_value=0.0, value=1000.0)

# Create input dictionary
input_data = {
    "SeniorCitizen": senior,
    "tenure": tenure,
    "MonthlyCharges": monthly_charges,
    "TotalCharges": total_charges,
    "gender_Male": 1 if gender == "Male" else 0,
    "Partner_Yes": 1 if partner == "Yes" else 0,
    "Dependents_Yes": 1 if dependents == "Yes" else 0,
    "PhoneService_Yes": 1 if phone_service == "Yes" else 0,
    "MultipleLines_No phone service": 1 if multiple_lines == "No phone service" else 0,
    "MultipleLines_Yes": 1 if multiple_lines == "Yes" else 0,
    "InternetService_Fiber optic": 1 if internet_service == "Fiber optic" else 0,
    "InternetService_No": 1 if internet_service == "No" else 0,
    "OnlineSecurity_No internet service": 1 if online_security == "No internet service" else 0,
    "OnlineSecurity_Yes": 1 if online_security == "Yes" else 0,
    "OnlineBackup_No internet service": 1 if online_backup == "No internet service" else 0,
    "OnlineBackup_Yes": 1 if online_backup == "Yes" else 0,
    "DeviceProtection_No internet service": 1 if device_protection == "No internet service" else 0,
    "DeviceProtection_Yes": 1 if device_protection == "Yes" else 0,
    "TechSupport_No internet service": 1 if tech_support == "No internet service" else 0,
    "TechSupport_Yes": 1 if tech_support == "Yes" else 0,
    "StreamingTV_No internet service": 1 if streaming_tv == "No internet service" else 0,
    "StreamingTV_Yes": 1 if streaming_tv == "Yes" else 0,
    "StreamingMovies_No internet service": 1 if streaming_movies == "No internet service" else 0,
    "StreamingMovies_Yes": 1 if streaming_movies == "Yes" else 0,
    "Contract_One year": 1 if contract == "One year" else 0,
    "Contract_Two year": 1 if contract == "Two year" else 0,
    "PaperlessBilling_Yes": 1 if paperless_billing == "Yes" else 0,
    "PaymentMethod_Credit card (automatic)": 1 if payment_method == "Credit card (automatic)" else 0,
    "PaymentMethod_Electronic check": 1 if payment_method == "Electronic check" else 0,
    "PaymentMethod_Mailed check": 1 if payment_method == "Mailed check" else 0
}

# Convert to dataframe
input_df = pd.DataFrame([input_data])

# Add missing columns
for col in feature_columns:
    if col not in input_df.columns:
        input_df[col] = 0

# Reorder columns
input_df = input_df[feature_columns]

# Prediction
if st.button("Predict Churn"):
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("⚠️ This customer is likely to churn.")
    else:
        st.success("✅ This customer is likely to stay.")