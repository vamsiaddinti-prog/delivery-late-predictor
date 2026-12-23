import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Delivery Late Predictor",
    page_icon="??"
)

# Load the trained model and scaler
saved_data = joblib.load("delivery_late_model.pkl")

model = saved_data["model"]
scaler = saved_data["scaler"]

# Application heading
st.title("?? Delivery Late Predictor")

st.write(
    "Enter delivery information to predict "
    "whether your delivery will be late."
)

# User inputs
distance = st.number_input(
    "Distance (kilometres)",
    value=8.0
)

time_left = st.number_input(
    "Time left (minutes)",
    value=15.0
)

# Prediction
if st.button("Predict Delivery Status"):

    new_delivery = pd.DataFrame({
        "distance_kilometers": [distance],
        "time_left_minutes": [time_left]
    })

    scaled_delivery = scaler.transform(new_delivery)

    prediction = model.predict(scaled_delivery)[0]

    probability = model.predict_proba(scaled_delivery)[0][1]

    if prediction == 1:
        st.error("Delivery is predicted to be Late!")
    else:
        st.success("Delivery is predicted to be On Time!")

    st.write(f"Probability of being late: {probability:.2%}")
