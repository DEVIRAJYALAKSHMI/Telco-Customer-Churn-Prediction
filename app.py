
import streamlit as st
import pandas as pd
import joblib
import json

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📡",
    layout="wide"
)

# Load trained model
model = joblib.load(
    "Models/churn_prediction_model.pkl"
)

# Load model metrics
with open("Models/metrics.json") as file:
    metrics = json.load(file)

st.title("📡 Telco Customer Churn Prediction")

st.write(
    "Predict whether a customer is likely to leave "
    "the telecom company."
)

st.divider()

st.header("Enter Customer Details")

col1, col2, col3 = st.columns(3)

with col1:
    gender = st.selectbox(
        "Gender", ["Female", "Male"]
    )

    senior = st.selectbox(
        "Senior Citizen", ["0", "1"]
    )

    partner = st.selectbox(
        "Partner", ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents", ["Yes", "No"]
    )

    tenure = st.slider(
        "Tenure (Months)", 0, 72, 12
    )

    phone = st.selectbox(
        "Phone Service", ["Yes", "No"]
    )

    multiple = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )

with col2:
    internet = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )

    backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"]
    )

    protection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"]
    )

    support = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )

    tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"]
    )

    movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"]
    )

with col3:
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    paperless = st.selectbox(
        "Paperless Billing", ["Yes", "No"]
    )

    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    monthly = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0
    )

    total = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=840.0
    )

st.divider()

if st.button("Predict Customer Churn", type="primary"):

    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    prediction = model.predict(customer)[0]

    probability = model.predict_proba(
        customer
    )[0][1]

    st.header("Prediction Result")

    st.metric(
        "Churn Probability",
        f"{probability * 100:.2f}%"
    )

    if prediction == 1:
        st.error("⚠️ Customer is likely to CHURN")
    else:
        st.success("✅ Customer is likely to STAY")

    st.progress(float(probability))

    st.caption(
        "Prediction is based on the trained "
        "machine learning model."
    )

st.divider()

st.header("Model Performance")

if "results" in metrics:
    results = metrics["results"]
else:
    results = metrics

performance = pd.DataFrame([results])

st.dataframe(
    performance,
    use_container_width=True
)
