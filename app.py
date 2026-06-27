import streamlit as st
import pandas as pd
import pickle


# ==============================
# LOAD MODEL + FEATURES
# ==============================

model = pickle.load(
    open(
        "model/xgb_churn_model.pkl",
        "rb"
    )
)


feature_names = pickle.load(
    open(
        "model/features.pkl",
        "rb"
    )
)



# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="wide"
)


st.title("🚀 Customer Churn Prediction System")

st.write(
"Predict customer churn risk using Machine Learning"
)



# ==============================
# INPUTS
# ==============================


tenure = st.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=100,
    value=5
)


monthly = st.number_input(
    "Monthly Charges",
    value=80.0
)


total = st.number_input(
    "Total Charges",
    value=400.0
)


support = st.number_input(
    "Support Calls",
    min_value=0,
    value=2
)



contract = st.selectbox(
    "Contract",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)



internet = st.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber optic",
        "No"
    ]
)



payment = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer",
        "Credit card"
    ]
)



# ==============================
# FEATURE ENGINEERING
# ==============================


if tenure == 0:
    avg_spend = total
else:
    avg_spend = total / tenure



if tenure <= 12:

    tenure_group = "New Customer"


elif tenure <= 24:

    tenure_group = "Regular Customer"


else:

    tenure_group = "Loyal Customer"




# ==============================
# DATAFRAME
# ==============================


input_data = pd.DataFrame({

    "tenure":[tenure],

    "MonthlyCharges":[monthly],

    "TotalCharges":[total],

    "SupportCalls":[support],

    "AverageSpend":[avg_spend],

    "Contract":[contract],

    "InternetService":[internet],

    "PaymentMethod":[payment],

    "TenureGroup":[tenure_group]

})



st.subheader("Customer Information")

st.dataframe(input_data)



# ==============================
# PREDICTION
# ==============================


if st.button("Predict Churn"):



    # encode same as training

    encoded_data = pd.get_dummies(
        input_data
    )


    # match training columns

    encoded_data = encoded_data.reindex(
        columns=feature_names,
        fill_value=0
    )



    prediction = model.predict(
        encoded_data
    )


    probability = model.predict_proba(
        encoded_data
    )


    risk = probability[0][1] * 100



    if prediction[0] == 1:


        st.error(
            "⚠️ Customer is likely to Churn"
        )


    else:


        st.success(
            "✅ Customer is likely to Stay"
        )



    st.metric(
        "Churn Probability",
        f"{risk:.2f}%"
    )



    # ==============================
    # BUSINESS INSIGHT
    # ==============================


    st.subheader(
        "Business Recommendation"
    )


    if risk > 70:

        st.write(
        """
        🔴 High Risk Customer

        - Offer discount
        - Contact customer
        - Improve support
        - Provide loyalty benefits
        """
        )


    elif risk > 40:

        st.write(
        """
        🟡 Medium Risk Customer

        - Monitor customer
        - Send retention offers
        """
        )


    else:

        st.write(
        """
        🟢 Low Risk Customer

        Customer is stable.
        """
        )