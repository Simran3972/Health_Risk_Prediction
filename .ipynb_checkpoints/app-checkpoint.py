import streamlit as st
import joblib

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
model = joblib.load("health_model.pkl")

# -----------------------------
# Title
# -----------------------------
st.title("🏥 Health Risk Prediction System")
st.markdown(
    "Predict whether a person is **Healthy** or **Unhealthy** using a trained **Random Forest Classifier**."
)

st.divider()

# ==========================================
# Personal Information
# ==========================================

with st.expander("📝 Enter Patient Details", expanded=True):
    st.subheader("👤 Personal Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.slider("Age", 0, 100, 25)
    
    with col2:
        bmi = st.number_input(
            "BMI",
            min_value=10.0,
            max_value=60.0,
            value=22.0
        )

# ==========================================
# Health Metrics
# ==========================================

    st.subheader("🩺 Health Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        blood_pressure = st.number_input(
            "Blood Pressure",
            value=120.0
        )
    
        glucose = st.number_input(
            "Glucose Level",
            value=100.0
        )
    
    with col2:
    
        cholesterol = st.number_input(
            "Cholesterol",
            value=180.0
        )
    
        heart_rate = st.number_input(
            "Heart Rate",
            value=72.0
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
            12.0,
            8.0
        )
    
        water = st.slider(
            "Water Intake (Litres)",
            0.0,
            8.0,
            2.5
        )
    
    with col2:
    
        exercise = st.slider(
            "Exercise Hours",
            0.0,
            8.0,
            1.0
        )
    
        stress = st.slider(
            "Stress Level",
            0.0,
            10.0,
            5.0
        )
    
    # ==========================================
    # Habits
    # ==========================================
    
    st.subheader("🚬 Habits")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        smoking = st.selectbox(
            "Smoking",
            ["No", "Yes"]
        )
    
    with col2:
    
        alcohol = st.selectbox(
            "Alcohol",
            ["No", "Yes"]
        )
    
    smoking = 1 if smoking == "Yes" else 0
    alcohol = 1 if alcohol == "Yes" else 0
    
    # ==========================================
    # Health Information
    # ==========================================
    
    st.subheader("🧠 Health Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
    
        diet = st.selectbox("Diet Score", [0,1,2])
    
        mental = st.selectbox("Mental Health", [0,1,2])
    
        medical = st.selectbox("Medical History", [0,1,2])
    
    with col2:
    
        physical = st.selectbox("Physical Activity", [0,1,2])
    
        allergies = st.selectbox("Allergies", [0,1,2])
    
    # ==========================================
    # Diet Type
    # ==========================================
    
    st.subheader("🥗 Diet Type")
    
    diet_type = st.radio(
        "Select Diet Type",
        ["Regular", "Vegetarian", "Vegan"],
        horizontal=True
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
        horizontal=True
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
    if st.button("🔄 Reset"):
        st.rerun()

if predict:

    input_data = [[
        age,
        bmi,
        blood_pressure,
        cholesterol,
        glucose,
        heart_rate,
        sleep,
        exercise,
        water,
        stress,
        smoking,
        alcohol,
        diet,
        mental,
        physical,
        medical,
        allergies,
        vegan,
        vegetarian,
        blood_ab,
        blood_b,
        blood_o
    ]]

    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)

    confidence = probability[0].max() * 100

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

    # ================================
    # HEALTH RECOMMENDATIONS
    # ================================

    with tab2:

        st.subheader("💡 Personalized Recommendations")
    
        if bmi >= 30:
            st.warning("⚖️ High BMI detected.")
    
        if smoking == 1:
            st.warning("🚭 Quit smoking.")
    
        if alcohol == 1:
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

    st.divider()

    st.caption(
        "©Simran Bhardwaj | MCA | NIT Kurukshetra"
    )