import streamlit as st
import pandas as pd
from datetime import datetime
from utils import (
    load_model,
    SMOKING_LEVELS,
    ALCOHOL_LEVELS,
    DEFAULT_VALUES,
    HEALTHY_PRESET,
    RISK_PRESET
)

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Health Risk Prediction",
    page_icon="🏥",
    layout="wide"
)

with st.sidebar:

    st.title("🏥 Health Risk Prediction System")
    st.caption("Machine Learning Based Health Assessment using Random Forest Classifier")

    st.divider()

    st.write("### Technologies Used")

    st.write("""
        - Python
        - Streamlit
        - Scikit-learn
        - Pandas
        - Random Forest
        """)

    st.divider()

    st.write("Developed by")

    st.write("**Simran Bhardwaj**")
    st.write("MCA, NIT Kurukshetra")

# -----------------------------
# Load Model
# -----------------------------
model = load_model()

# -----------------------------
# Title
# -----------------------------
st.title("🏥 Health Risk Prediction System")
st.markdown(
    "Predict whether a person is **Healthy** or **Unhealthy** using a trained **Random Forest Classifier**."
)

st.divider()

# -----------------------------
# Example Patient Presets
# -----------------------------

for _key, _value in DEFAULT_VALUES.items():
    st.session_state.setdefault(_key, _value)

st.session_state.setdefault("history", [])

st.subheader("🧪 Try an Example Patient")
st.caption(
    "Real patient profiles from the training dataset — load one to try the app "
    "instantly without entering data manually."
)

preset_col1, preset_col2, preset_col3 = st.columns(3)

with preset_col1:
    if st.button("✅ Load Healthy Sample", use_container_width=True):
        st.session_state.update(HEALTHY_PRESET)

with preset_col2:
    if st.button("⚠️ Load High-Risk Sample", use_container_width=True):
        st.session_state.update(RISK_PRESET)

with preset_col3:
    if st.button("↩️ Load Default Values", use_container_width=True):
        st.session_state.update(DEFAULT_VALUES)

st.divider()

# ==========================================
# Personal Information
# ==========================================

with st.expander("📝 Enter Patient Details", expanded=True):
    st.subheader("👤 Personal Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.slider("Age", 0, 100, key="age")
    
    with col2:
        bmi = st.number_input(
            "BMI",
            min_value=19.0,
            max_value=32.0,
            key="bmi"
        )

# ==========================================
# Health Metrics
# ==========================================

    st.subheader("🩺 Health Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        blood_pressure = st.number_input(
            "Blood Pressure",
            min_value=22.0,
            max_value=225.0,
            key="blood_pressure"
        )
    
        glucose = st.number_input(
            "Glucose Level",
            min_value=93.0,
            max_value=107.0,
            key="glucose"
        )
    
    with col2:
    
        cholesterol = st.number_input(
            "Cholesterol",
            min_value=192.0,
            max_value=207.0,
            key="cholesterol"
        )
    
        heart_rate = st.number_input(
            "Heart Rate",
            min_value=67.0,
            max_value=80.0,
            key="heart_rate"
        )
    
    # ==========================================
    # Lifestyle
    # ==========================================
    
    st.subheader("🏃 Lifestyle")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        sleep = st.slider(
            "Sleep Hours",
            0.0,
            14.0,
            key="sleep"
        )
    
        water = st.slider(
            "Water Intake (Litres)",
            0.0,
            8.0,
            key="water"
        )
    
    with col2:
    
        exercise = st.slider(
            "Exercise Hours",
            0.0,
            8.0,
            key="exercise"
        )
    
        stress = st.slider(
            "Stress Level",
            0.0,
            12.0,
            key="stress"
        )
    
    # ==========================================
    # Habits
    # ==========================================
    
    st.subheader("🚬 Habits")
    
    col1, col2 = st.columns(2)

    with col1:
    
        smoking_label = st.selectbox(
            "Smoking",
            SMOKING_LEVELS,
            key="smoking"
        )
    
    with col2:
    
        alcohol_label = st.selectbox(
            "Alcohol",
            ALCOHOL_LEVELS,
            key="alcohol"
        )
    
    smoking = SMOKING_LEVELS.index(smoking_label)
    alcohol = ALCOHOL_LEVELS.index(alcohol_label)
    
    # ==========================================
    # Health Information
    # ==========================================
    
    st.subheader("🧠 Health Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        diet = st.selectbox("Diet Score", [0,1,2], key="diet")
    
        mental = st.selectbox("Mental Health", [0,1,2], key="mental")
    
        medical = st.selectbox("Medical History", [0,1,2], key="medical")
    
    with col2:
    
        physical = st.selectbox("Physical Activity", [0,1,2], key="physical")
    
        allergies = st.selectbox("Allergies", [0,1,2], key="allergies")
    
    # ==========================================
    # Diet Type
    # ==========================================
    
    st.subheader("🥗 Diet Type")
    
    diet_type = st.radio(
        "Select Diet Type",
        ["Regular", "Vegetarian", "Vegan"],
        horizontal=True,
        key="diet_type"
    )
    
    vegan = diet_type == "Vegan"
    vegetarian = diet_type == "Vegetarian"
    
    # ==========================================
    # Blood Group
    # ==========================================
    
    st.subheader("🩸 Blood Group")
    
    blood = st.radio(
        "Select Blood Group",
        ["A", "AB", "B", "O"],
        horizontal=True,
        key="blood"
    )
    
    blood_ab = blood == "AB"
    blood_b = blood == "B"
    blood_o = blood == "O"

st.divider()

col1, col2 = st.columns([3,1])

with col1:
    predict = st.button(
        "🔍 Predict Health Status",
        use_container_width=True
    )

with col2:
    pass  # Reset button removed: st.rerun() alone does not clear widget values

if predict:

    input_data = pd.DataFrame([{
        "Age": age,
        "BMI": bmi,
        "Blood_Pressure": blood_pressure,
        "Cholesterol": cholesterol,
        "Glucose_Level": glucose,
        "Heart_Rate": heart_rate,
        "Sleep_Hours": sleep,
        "Exercise_Hours": exercise,
        "Water_Intake": water,
        "Stress_Level": stress,
        "Smoking": smoking,
        "Alcohol": alcohol,
        "Diet": diet,
        "MentalHealth": mental,
        "PhysicalActivity": physical,
        "MedicalHistory": medical,
        "Allergies": allergies,
        "Diet_Type__Vegan": vegan,
        "Diet_Type__Vegetarian": vegetarian,
        "Blood_Group_AB": blood_ab,
        "Blood_Group_B": blood_b,
        "Blood_Group_O": blood_o
    }])[model.feature_names_in_]

    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)

    confidence = probability[0].max() * 100

    st.session_state.history.insert(0, {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Age": age,
        "BMI": bmi,
        "Prediction": "Healthy" if prediction[0] == 0 else "High Health Risk",
        "Confidence (%)": round(confidence, 2)
    })
    st.session_state.history = st.session_state.history[:20]  # keep the most recent 20

    st.divider()

    tab1, tab2, tab3 = st.tabs([
        "📈 Prediction",
        "💡 Recommendations",
        "ℹ️ Model Info"
    ])

    

    with tab1:

        st.subheader("Prediction Result")
    
        if prediction[0] == 0:

            st.success("""
            ## ✅ HEALTHY

            The patient is predicted to be healthy.
            """)

        else:

            st.error("""
            ## ⚠️ HIGH HEALTH RISK
    
            The patient may require further medical evaluation.
            """)
    
        st.subheader("Prediction Confidence")
    
        st.progress(confidence / 100)
    
        st.metric(
            "Confidence",
            f"{confidence:.2f}%"
        )

        st.caption(
            "⚠️ This is a machine learning estimate, not a medical diagnosis. "
            "Predictions are most reliable when inputs fall within typical ranges "
            "seen in the training data, and should not replace professional medical advice."
        )

        st.subheader("📄 Download Report")

        result_label = "Healthy" if prediction[0] == 0 else "High Health Risk"
        report_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        report_text = f"""HEALTH RISK PREDICTION REPORT
Generated: {report_timestamp}

RESULT
------
Prediction: {result_label}
Confidence: {confidence:.2f}%

PATIENT DETAILS
----------------
Age: {age}
BMI: {bmi}
Blood Pressure: {blood_pressure}
Cholesterol: {cholesterol}
Glucose Level: {glucose}
Heart Rate: {heart_rate}
Sleep Hours: {sleep}
Exercise Hours: {exercise}
Water Intake (Litres): {water}
Stress Level: {stress}
Smoking: {SMOKING_LEVELS[smoking]}
Alcohol: {ALCOHOL_LEVELS[alcohol]}
Diet Score: {diet}
Mental Health: {mental}
Physical Activity: {physical}
Medical History: {medical}
Allergies: {allergies}
Diet Type: {diet_type}
Blood Group: {blood}

DISCLAIMER
----------
This is a machine learning estimate, not a medical diagnosis.
It should not replace professional medical advice.

Generated by Health Risk Prediction System
Simran Bhardwaj | MCA, NIT Kurukshetra
"""

        st.download_button(
            "⬇️ Download Prediction Report (.txt)",
            data=report_text,
            file_name=f"health_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )

    # ================================
    # HEALTH RECOMMENDATIONS
    # ================================

    with tab2:

        st.subheader("💡 Personalized Recommendations")
    
        if bmi >= 30:
            st.warning("⚖️ High BMI detected.")
    
        if smoking >= 1:
            st.warning("🚭 Quit smoking.")
    
        if alcohol >= 1:
            st.warning("🍺 Reduce alcohol consumption.")
    
        if sleep < 6:
            st.warning("😴 Improve your sleep.")
    
        if water < 2:
            st.warning("💧 Drink more water.")
    
        if stress >= 8:
            st.warning("🧘 Reduce stress.")
    
        if exercise < 1:
            st.warning("🏃 Exercise more.")
    
        if (
            bmi < 30 and
            smoking == 0 and
            alcohol == 0 and
            sleep >= 6 and
            water >= 2 and
            stress < 8 and
            exercise >= 1
        ):
            st.success("🎉 Excellent lifestyle! Keep it up.")

    with tab3:

        st.info("""
            ### 🤖 Model Details
            
            **Algorithm:** Random Forest Classifier
            
            **Training Samples:** 9549
            
            **Features:** 22
            
            **Prediction Classes:** Healthy / Unhealthy
            """)

        st.subheader("🏆 Model Comparison")

        st.caption(
            "Five classifiers were trained and compared during development. "
            "Recall was prioritized over accuracy, since missing a genuinely "
            "at-risk patient (a false negative) is more costly than a false alarm."
        )

        comparison_df = pd.DataFrame({
            "Model": [
                "Logistic Regression",
                "KNN",
                "Random Forest ⭐",
                "Gradient Boosting",
                "Voting Classifier"
            ],
            "Recall (%)": [82.8, 88.3, 95.8, 94.9, 93.0],
            "Accuracy (%)": [81.4, 88.3, 93.8, 93.0, 91.6]
        })

        st.dataframe(
            comparison_df.style.highlight_max(
                subset=["Recall (%)", "Accuracy (%)"],
                color="#2e7d32"
            ),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "⭐ Random Forest was selected for deployment based on the highest recall."
        )

        st.subheader("📊 Feature Importance")

        st.caption(
            "Which factors influence the model's predictions the most, "
            "based on what it learned during training."
        )

        importances = pd.Series(
            model.feature_importances_,
            index=model.feature_names_in_
        ).sort_values(ascending=False)

        st.bar_chart(importances)

    st.divider()

    st.caption(
        "©Simran Bhardwaj | MCA | NIT Kurukshetra"
    )

    st.info("📜 View all predictions made this session on the **History** page (see sidebar).")