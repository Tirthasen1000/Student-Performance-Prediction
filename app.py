import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt

# Load model
model = joblib.load("models/rf_model.pkl")

st.title("🎓 Student Performance Predictor")

# Inputs
study_hours = st.slider("Study Hours", 1.0, 10.0, 5.0)
attendance = st.slider("Attendance (%)", 50.0, 100.0, 75.0)
sleep_hours = st.slider("Sleep Hours", 4.0, 9.0, 6.0)
previous_marks = st.slider("Previous Marks", 40.0, 100.0, 70.0)

if st.button("Predict"):
    data = pd.DataFrame({
        "study_hours": [study_hours],
        "attendance": [attendance],
        "sleep_hours": [sleep_hours],
        "previous_marks": [previous_marks]
    })

    prediction = model.predict(data)[0]
    st.success(f"Predicted Score: {prediction:.2f}")

# Feature Importance
st.subheader("Feature Importance")

importances = model.feature_importances_
features = ["study_hours", "attendance", "sleep_hours", "previous_marks"]

fig, ax = plt.subplots()
ax.barh(features, importances)
st.pyplot(fig)