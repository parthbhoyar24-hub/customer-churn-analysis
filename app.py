
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.append(str(PROJECT_ROOT / "python"))

from predict import predict_churn

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("Customer Churn Analysis & Prediction")
st.subheader("Machine Learning Based Customer Retention System")
st.caption("Analyse customer behaviour and identify potential churn.")

st.divider()

# Customer form
with st.form("customer_form"):

    st.header("Customer Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
        Partner = st.selectbox("Partner", ["Yes", "No"])
        Dependents = st.selectbox("Dependents", ["Yes", "No"])
        tenure = st.number_input("Tenure (Months)", 0, 72, 12)
        PhoneService = st.selectbox("Phone Service", ["Yes", "No"])
        MultipleLines = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

    with col2:
        InternetService = st.selectbox(
            "Internet Service", ["DSL", "Fiber optic", "No"]
        )
        OnlineSecurity = st.selectbox(
            "Online Security", ["Yes", "No", "No internet service"]
        )
        OnlineBackup = st.selectbox(
            "Online Backup", ["Yes", "No", "No internet service"]
        )
        DeviceProtection = st.selectbox(
            "Device Protection", ["Yes", "No", "No internet service"]
        )
        TechSupport = st.selectbox(
            "Tech Support", ["Yes", "No", "No internet service"]
        )
        StreamingTV = st.selectbox(
            "Streaming TV", ["Yes", "No", "No internet service"]
        )
        StreamingMovies = st.selectbox(
            "Streaming Movies", ["Yes", "No", "No internet service"]
        )

    with col3:
        Contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )
        PaperlessBilling = st.selectbox(
            "Paperless Billing", ["Yes", "No"]
        )
        PaymentMethod = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )
        MonthlyCharges = st.number_input(
            "Monthly Charges", min_value=0.0, value=70.0
        )
        TotalCharges = st.number_input(
            "Total Charges", min_value=0.0, value=840.0
        )

    submitted = st.form_submit_button(
        "Predict Customer Churn",
        use_container_width=True
    )

# Prediction
if submitted:

    customer_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": SeniorCitizen,
        "Partner": Partner,
        "Dependents": Dependents,
        "tenure": tenure,
        "PhoneService": PhoneService,
        "MultipleLines": MultipleLines,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "OnlineBackup": OnlineBackup,
        "DeviceProtection": DeviceProtection,
        "TechSupport": TechSupport,
        "StreamingTV": StreamingTV,
        "StreamingMovies": StreamingMovies,
        "Contract": Contract,
        "PaperlessBilling": PaperlessBilling,
        "PaymentMethod": PaymentMethod,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges
    }])

    result = predict_churn(customer_data)

    probability = result["Churn_Probability"].iloc[0]
    prediction = result["Predicted_Churn"].iloc[0]
    risk = result["Risk_Category"].iloc[0]

    st.divider()
    st.header("Prediction Results")

    # Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Churn Probability",
        f"{probability:.2%}"
    )

    col2.metric(
        "Predicted Churn",
        prediction
    )

    col3.metric(
        "Risk Category",
        risk
    )

    # Probability progress bar
    st.subheader("Churn Risk Analysis")
    st.progress(float(probability))
    st.caption(f"Estimated churn probability: {probability:.2%}")

    # Risk indicator
    if risk == "High Risk":
        st.error("HIGH RISK — Immediate customer retention action recommended.")

    elif risk == "Medium Risk":
        st.warning("MEDIUM RISK — Customer monitoring and engagement recommended.")

    else:
        st.success("LOW RISK — Customer is currently less likely to churn.")

    # Recommendations
    st.divider()
    st.header("Customer Retention Recommendations")

    recommendations = []

    if risk == "High Risk":
        recommendations.append(
            "Contact the customer proactively with a personalised retention offer."
        )

    elif risk == "Medium Risk":
        recommendations.append(
            "Monitor customer activity and offer suitable loyalty benefits."
        )

    if Contract == "Month-to-month":
        recommendations.append(
            "Offer discounts or benefits for switching to a long-term contract."
        )

    if tenure <= 12:
        recommendations.append(
            "Provide onboarding assistance and first-year customer benefits."
        )

    if TechSupport == "No":
        recommendations.append(
            "Offer a technical support package to improve service experience."
        )

    if MonthlyCharges > 70.35:
        recommendations.append(
            "Review the customer's bill and suggest a suitable cost-effective plan."
        )

    if PaymentMethod == "Electronic check":
        recommendations.append(
            "Encourage convenient automatic payment options."
        )

    if not recommendations:
        recommendations.append(
            "Continue regular customer engagement and satisfaction monitoring."
        )

    for i, recommendation in enumerate(recommendations, 1):
        with st.container(border=True):
            st.write(f"**{i}.** {recommendation}")

    st.caption(
        "Note: Predictions are model estimates, not guarantees of customer behaviour."
    )
