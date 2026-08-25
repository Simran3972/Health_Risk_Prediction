"""
Shared constants and helpers used across app.py and the pages/ scripts.
Keeping these in one place avoids duplicating logic across multiple pages.
"""

import streamlit as st
import joblib

MODEL_PATH = "health_model.pkl"

SMOKING_LEVELS = ["Never", "Occasionally", "Regularly"]
ALCOHOL_LEVELS = ["Never", "Occasionally", "Regularly"]

DEFAULT_VALUES = {
    "age": 25, "bmi": 25.0, "blood_pressure": 120.0, "glucose": 100.0,
    "cholesterol": 199.0, "heart_rate": 72.0, "sleep": 8.0, "water": 2.5,
    "exercise": 1.0, "stress": 5.0, "smoking": "Never", "alcohol": "Never",
    "diet": 0, "mental": 0, "medical": 0, "physical": 0, "allergies": 0,
    "diet_type": "Regular", "blood": "A"
}

# Real rows pulled from novagen_dataset.csv (Target=0 and Target=1),
# chosen to clearly illustrate a healthy vs. high-risk lifestyle profile.
HEALTHY_PRESET = {
    "age": 88, "bmi": 24.0, "blood_pressure": 134.0, "glucose": 95.0,
    "cholesterol": 205.0, "heart_rate": 72.0, "sleep": 8.0, "water": 3.0,
    "exercise": 3.0, "stress": 1.0, "smoking": "Never", "alcohol": "Never",
    "diet": 0, "mental": 2, "medical": 1, "physical": 1, "allergies": 2,
    "diet_type": "Vegan", "blood": "A"
}

RISK_PRESET = {
    "age": 24, "bmi": 28.0, "blood_pressure": 81.0, "glucose": 101.0,
    "cholesterol": 198.0, "heart_rate": 73.0, "sleep": 3.0, "water": 4.0,
    "exercise": 2.0, "stress": 8.0, "smoking": "Occasionally", "alcohol": "Regularly",
    "diet": 2, "mental": 2, "medical": 0, "physical": 1, "allergies": 0,
    "diet_type": "Regular", "blood": "O"
}


@st.cache_resource
def load_model():
    """Load the trained Random Forest model, cached across reruns and pages."""
    try:
        return joblib.load(MODEL_PATH)
    except FileNotFoundError:
        st.error("Model file not found. Please ensure health_model.pkl is in the app directory.")
        st.stop()