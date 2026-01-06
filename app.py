import streamlit as st
import pandas as pd
import joblib

# =============================
# Load model
# =============================
model = joblib.load("extra_trees_model.pkl")

# =============================
# Load encoders
# =============================
encoders = {
    "Sex": joblib.load("le_Sex_encoder.pkl"),
    "Housing": joblib.load("le_Housing_encoder.pkl"),
    "Saving accounts": joblib.load("le_Saving accounts_encoder.pkl"),
    "Checking account": joblib.load("le_Checking account_encoder.pkl"),
    "Job": joblib.load("le_Job_encoder.pkl"),
    "Purpose": joblib.load("le_Purpose_encoder.pkl"),
}

# =============================
# Streamlit UI
# =============================
st.title("Credit Risk Prediction App")

age = st.number_input("Age", 18, 80, 30)
sex = st.selectbox("Sex", ["male", "female"])
job = st.number_input("Job (0–3)", 0, 3, 1)
housing = st.selectbox("Housing", ["own", "rent", "free"])
saving_accounts = st.selectbox("Saving accounts", ["little", "moderate", "quite rich", "rich"])
checking_account = st.selectbox("Checking account", ["little", "moderate", "rich", "quite rich"])
purpose = st.selectbox("Purpose", [
    "car", "education", "furniture/equipment", "radio/TV",
    "domestic appliances", "repairs", "business", "vacation/others"
])
credit_amount = st.number_input("Credit amount", min_value=100, value=1000)
duration = st.number_input("Duration", min_value=1, value=12)

# =============================
# Prediction
# =============================
if st.button("Predict"):
    input_data = pd.DataFrame({
        "Age": [age],
        "Sex": [encoders["Sex"].transform([sex])[0]],
        "Job": [job],
        "Housing": [encoders["Housing"].transform([housing])[0]],
        "Saving accounts": [encoders["Saving accounts"].transform([saving_accounts])[0]],
        "Checking account": [encoders["Checking account"].transform([checking_account])[0]],
        "Credit amount": [credit_amount],
        "Duration": [duration],
        "Purpose": [encoders["Purpose"].transform([purpose])[0]],
    })

    prediction = model.predict(input_data)[0]
    result = "Good Credit Risk" if prediction == 1 else "Bad Credit Risk"
    st.success(f"Predicted Credit Risk: **{result}**")
