import streamlit as st
import pickle
import pandas as pd

# Load full ML pipeline
model = pickle.load(open("crop_pipeline.pkl", "rb"))

st.set_page_config(page_title="Crop Yield Prediction", layout="centered")

st.title("🌾 Crop Yield Prediction System")
st.write("Enter agricultural and climate details to predict yield")

# ---- INPUTS ----
year = st.number_input("Year", min_value=1960, max_value=2100, step=1)

item = st.text_input("Crop Type (Item)", "Wheat")

area = st.number_input("Cultivation Area (hectares)", min_value=0.0)
avg_rain = st.number_input("Average Rainfall (mm/year)", min_value=0.0)
avg_temp = st.number_input("Average Temperature (°C)", min_value=-20.0)
pesticides = st.number_input("Pesticides Used (tonnes)", min_value=0.0)

# ---- PREDICT ----
if st.button("Predict Yield"):
    input_df = pd.DataFrame([{
        "Year": int(year),
        "Item": str(item),
        "Area": float(area),
        "average_rain_fall_mm_per_year": float(avg_rain),
        "avg_temp": float(avg_temp),
        "pesticides_tonnes": float(pesticides)
    }])

    prediction = model.predict(input_df)
    st.success(f"🌱 Predicted Crop Yield: {prediction[0]:.2f}")