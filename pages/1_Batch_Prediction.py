import streamlit as st
import pandas as pd
from utils import load_model

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Batch Prediction",
    page_icon="📂",
    layout="wide"
)

with st.sidebar:
    st.title("📂 Batch Prediction")
    st.caption("Upload a CSV of multiple patients and get predictions for all of them at once.")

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
st.title("📂 Batch Prediction (CSV Upload)")
st.markdown(
    "Upload a CSV of multiple patients to get health risk predictions for all of them at once."
)

st.divider()

expected_columns = list(model.feature_names_in_)

with st.expander("ℹ️ Expected CSV format", expanded=True):
    st.write(
        "Your CSV must contain exactly these columns, in any order "
        "(values for Smoking/Alcohol/Diet/etc. should be numeric, "
        "and Diet_Type_/Blood_Group_ columns should be True/False or 1/0):"
    )
    st.code(", ".join(expected_columns))

    template_df = pd.DataFrame(columns=expected_columns)
    st.download_button(
        "⬇️ Download empty CSV template",
        data=template_df.to_csv(index=False),
        file_name="patient_template.csv",
        mime="text/csv"
    )

uploaded_file = st.file_uploader("Upload patient data (CSV)", type=["csv"])

if uploaded_file is not None:

    try:
        batch_df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Could not read the CSV file: {e}")
        st.stop()

    missing_cols = set(expected_columns) - set(batch_df.columns)
    extra_cols = set(batch_df.columns) - set(expected_columns)

    if missing_cols:
        st.error(
            "The uploaded file is missing required columns: "
            f"{', '.join(sorted(missing_cols))}. "
            "Download the template above for the exact format."
        )
        st.stop()

    if extra_cols:
        st.warning(
            f"Ignoring unexpected columns not used by the model: {', '.join(sorted(extra_cols))}"
        )

    batch_input = batch_df[expected_columns]

    if batch_input.isnull().any().any():
        st.error("The uploaded file contains missing values. Please fill in all fields and re-upload.")
        st.stop()

    batch_predictions = model.predict(batch_input)
    batch_probabilities = model.predict_proba(batch_input)
    batch_confidence = batch_probabilities.max(axis=1) * 100

    results_df = batch_df.copy()
    results_df["Prediction"] = ["Healthy" if p == 0 else "High Health Risk" for p in batch_predictions]
    results_df["Confidence (%)"] = batch_confidence.round(2)

    st.success(f"Predictions generated for {len(results_df)} patients.")

    st.subheader("Results")
    st.dataframe(results_df, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Healthy", int((batch_predictions == 0).sum()))
    with col2:
        st.metric("High Health Risk", int((batch_predictions == 1).sum()))

    st.download_button(
        "⬇️ Download results as CSV",
        data=results_df.to_csv(index=False),
        file_name="batch_predictions.csv",
        mime="text/csv"
    )

    st.caption(
        "⚠️ These are machine learning estimates, not medical diagnoses. "
        "Results should not replace professional medical advice."
    )