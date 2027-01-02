
import streamlit as st
import numpy as np
import pickle

with open("crop_recommendation_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="Smart Agriculture", page_icon="🌱")

st.title("🌱 Smart Agriculture")
st.subheader("Crop Recommendation System")

st.write("Enter soil and weather details below.")

N = st.number_input("Nitrogen (N)", min_value=0.0, value=90.0)
P = st.number_input("Phosphorus (P)", min_value=0.0, value=42.0)
K = st.number_input("Potassium (K)", min_value=0.0, value=43.0)
temperature = st.number_input("Temperature (°C)", value=20.87)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=82.0)
ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=202.93)

if st.button("🌾 Recommend Crop"):
    data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    prediction = model.predict(data)
    st.success("Recommended Crop: " + prediction[0].capitalize())
