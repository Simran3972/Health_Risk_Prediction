import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Prediction History",
    page_icon="🕒",
    layout="wide"
)

with st.sidebar:
    st.title("🕒 Prediction History")
    st.caption("A running log of predictions made during this session.")

    st.divider()

    st.write("Developed by")
    st.write("**Simran Bhardwaj**")
    st.write("MCA, NIT Kurukshetra")

# -----------------------------
# Title
# -----------------------------
st.title("🕒 Recent Predictions")

st.divider()

if "history" not in st.session_state or not st.session_state.history:
    st.info(
        "No predictions yet. Go to the main page, fill in patient details "
        "(or load an example patient), and click **Predict Health Status**."
    )
else:
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"Showing the {len(st.session_state.history)} most recent predictions from this session.")

    with col2:
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.history = []
            st.rerun()

    history_df = pd.DataFrame(st.session_state.history)
    st.dataframe(history_df, use_container_width=True, hide_index=True)

    healthy_count = (history_df["Prediction"] == "Healthy").sum()
    risk_count = (history_df["Prediction"] == "High Health Risk").sum()

    metric_col1, metric_col2 = st.columns(2)
    with metric_col1:
        st.metric("Healthy predictions", int(healthy_count))
    with metric_col2:
        st.metric("High Risk predictions", int(risk_count))

    st.caption(
        "History is kept only for this browser session and is cleared when the app restarts."
    )