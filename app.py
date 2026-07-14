import streamlit as st
import joblib

# -------------------------
# Load Model
# -------------------------
model = joblib.load("model.pkl")

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗️",
    layout="centered"
)

st.title("🏗️ Concrete Strength Prediction")
st.write(
    "Enter the concrete ingredients below and click **Predict Strength**."
)

st.divider()

cement = st.number_input(
    "Cement (kg/m³)",
    min_value=0.0,
    value=300.0
)

slag = st.number_input(
    "Blast Furnace Slag (kg/m³)",
    min_value=0.0,
    value=50.0
)

ash = st.number_input(
    "Fly Ash (kg/m³)",
    min_value=0.0,
    value=20.0
)

water = st.number_input(
    "Water (kg/m³)",
    min_value=0.0,
    value=180.0
)

superplastic = st.number_input(
    "Superplasticizer (kg/m³)",
    min_value=0.0,
    value=8.0
)

coarseagg = st.number_input(
    "Coarse Aggregate (kg/m³)",
    min_value=0.0,
    value=1000.0
)

fineagg = st.number_input(
    "Fine Aggregate (kg/m³)",
    min_value=0.0,
    value=750.0
)

age = st.slider(
    "Age (Days)",
    1,
    365,
    28
)

if st.button("Predict Strength"):

    sample = [[
        cement,
        slag,
        ash,
        water,
        superplastic,
        coarseagg,
        fineagg,
        age
    ]]

    prediction = model.predict(sample)

    st.success(
        f"Predicted Concrete Strength: **{prediction[0]:.2f} MPa**"
    )
