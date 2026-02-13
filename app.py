import streamlit as st
import numpy as np
import pickle

# Page Config
st.set_page_config(page_title="Earthquake Prediction", layout="centered")

# Credentials
USERNAME = "admin"
PASSWORD = "admin123"

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Load model
model = pickle.load(open("RF_model.pkl", "rb"))
scaler = pickle.load(open("scalar.pkl", "rb"))

# Login Page
def login_page():
    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.success("Login Successful")
        else:
            st.error("Invalid Credentials")

# Prediction Page
def prediction_page():
    st.title("🌍 Earthquake Magnitude Prediction")

    latitude = st.number_input("Latitude", -90.0, 90.0)
    longitude = st.number_input("Longitude", -180.0, 180.0)
    depth = st.number_input("Depth (km)", 0.0)

    if st.button("Predict"):
        input_data = np.array([[latitude, longitude, depth]])
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        st.success(f"Predicted Magnitude: {prediction[0]:.2f}")

    if st.button("Logout"):
        st.session_state.logged_in = False

# Routing
if st.session_state.logged_in:
    prediction_page()
else:
    login_page()
