import streamlit as st
import pandas as pd
import joblib
import json
import os
import matplotlib.pyplot as plt
import plotly.express as px
import io

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Insider Threat Risk Scoring Model",
    page_icon="▣",
    layout="wide"
)

# ======================================================
# BASIC STYLING
# ======================================================
st.markdown(
    """
    <style>
    .stApp { background-color: #0a1f44; color: #ffffff; }
    .stButton>button { background-color: #0057b7; color: white; }
    .stDownloadButton>button { background-color: #0057b7; color: white; }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Behavioural Risk Scoring Model for Insider Threats in Private Healthcare")
st.markdown("This dashboard predicts insider threat risk levels using behavioural and cybersecurity indicators.")

# ======================================================
# LOAD MODEL & FEATURES
# ======================================================
model_path = "results/random_forest_model.joblib"
feature_path = "results/feature_names.json"

if not os.path.exists(model_path) or not os.path.exists(feature_path):
    st.error("⚠ Model files not found. Please run model_training.py first.")
    st.stop()

model = joblib.load(model_path)
with open(feature_path, "r") as f:
    model_features = json.load(f)

risk_map = {0: "Low", 1: "Medium", 2: "High"}
st.success(" Model and feature list loaded successfully")

# ======================================================
# STEP 13.3 – CSV VALIDATION
# ======================================================
REQUIRED_COLS = [
    "Access_Count", "Off_Hours_Access", "File_Downloads", "Failed_Logins",
    "Stress_Level", "Job_Satisfaction",
    "Role_Admin", "Role_Technician", "Role_Doctor", "Role_Nurse", "Role_Clerk",
    "Dept_ER", "Dept_ICU", "Dept_Surgery", "Dept_Administration", "Dept_Radiology"
]

RANGES = {
    "Access_Count": (0, 500),
    "Off_Hours_Access": (0, 100),
    "File_Downloads": (0, 500),
    "Failed_Logins": (0, 50),
    "Stress_Level": (1, 10),
    "Job_Satisfaction": (1, 10),
}


def validate_csv(input_df: pd.DataFrame) -> list:
    errors = []

    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        return [f"Missing required columns: {missing}"]

    for col in RANGES:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[list(RANGES.keys())].isna().any().any():
        errors.append("Invalid or missing numeric values detected.")

    for col, (low, high) in RANGES.items():
        if not df[col].between(low, high).all():
            errors.append(f"'{col}' values must be between {low} and {high}.")

    role_cols = [c for c in REQUIRED_COLS if c.startswith("Role_")]
    dept_cols = [c for c in REQUIRED_COLS if c.startswith("Dept_")]

    for col in role_cols + dept_cols:
        if not df[col].isin([0, 1]).all():
            errors.append(f"'{col}' must contain only 0 or 1.")

    if not (df[role_cols].sum(axis=1) == 1).all():
        errors.append("Each row must have exactly ONE role set to 1.")

    if not (df[dept_cols].sum(axis=1) == 1).all():
        errors.append("Each row must have exactly ONE department set to 1.")

    return errors


# ======================================================
# TABS
# ======================================================
tab1, tab2, tab3 = st.tabs(["Manual Input", "Batch Upload", "Analytics"])

# ======================================================
# TAB 1 – MANUAL INPUT
# ======================================================
with tab1:
    st.header(" Predict Risk for a New User")

    col1, col2 = st.columns(2)
    with col1:
        access_count = st.number_input("Access Count", 0, 500, 120)
        off_hours_access = st.number_input("Off-Hours Access", 0, 100, 10)
        file_downloads = st.number_input("File Downloads", 0, 500, 20)

    with col2:
        failed_logins = st.number_input("Failed Login Attempts", 0, 50, 2)
        stress_level = st.slider("Stress Level", 1, 10, 5)
        job_satisfaction = st.slider("Job Satisfaction", 1, 10, 7)

    role = st.selectbox("User Role", ["Admin", "Technician", "Doctor", "Nurse", "Clerk"])
    department = st.selectbox("Department", ["ER", "ICU", "Surgery", "Administration", "Radiology"])

    manual_df = pd.DataFrame([{
        "Access_Count": access_count,
        "Off_Hours_Access": off_hours_access,
        "File_Downloads": file_downloads,
        "Failed_Logins": failed_logins,
        "Stress_Level": stress_level,
        "Job_Satisfaction": job_satisfaction,
        f"Role_{role}": 1,
        f"Dept_{department}": 1
    }]).reindex(columns=model_features, fill_value=0)

    if st.button(" Predict Risk"):
        prediction = model.predict(manual_df)[0]
        st.subheader(f"Predicted Risk Level: **{risk_map[prediction]}**")

# ======================================================
# TAB 2 – BATCH UPLOAD
# ======================================================
with tab2:
    st.header(" Upload CSV for Batch Prediction")

    template = pd.DataFrame([{c: 0 for c in REQUIRED_COLS}])
    template.loc[0, ["Stress_Level", "Job_Satisfaction", "Role_Nurse", "Dept_ER"]] = [5, 7, 1, 1]

    st.download_button(
        "⬇ Download CSV Template",
        template.to_csv(index=False).encode("utf-8"),
        "batch_template.csv",
        "text/csv"
    )

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        validation_errors = validate_csv(df.copy())

        if validation_errors:
            st.error("❌ CSV validation failed:")
            for e in validation_errors:
                st.write(f"• {e}")
            st.stop()

        df_model = df.reindex(columns=model_features, fill_value=0)
        preds = model.predict(df_model)

        df["Predicted_Risk_Level"] = [risk_map[p] for p in preds]
        st.success("✅ Predictions completed")
        st.dataframe(df.head(30))

        st.download_button(
            " Download Predictions",
            df.to_csv(index=False).encode("utf-8"),
            "predicted_risks.csv",
            "text/csv"
        )

        st.session_state["predictions"] = df

# ======================================================
# TAB 3 – ANALYTICS
# ======================================================
with tab3:
    st.header(" Risk Analytics")

    if "predictions" not in st.session_state:
        st.info("Upload a CSV in Batch Upload to view analytics.")
    else:
        analytics_df = st.session_state["predictions"]
        risk_counts = analytics_df["Predicted_Risk_Level"].value_counts()

        # Bar chart
        fig_bar = px.bar(
            x=risk_counts.index,
            y=risk_counts.values,
            labels={"x": "Risk Level", "y": "Number of Users"},
            title="Predicted Risk Level Distribution"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

        # ✅ STANDARD SMALL–MEDIUM PIE CHART
        fig_pie, ax = plt.subplots(figsize=(5, 5))
        ax.pie(
            risk_counts.values,
            labels=risk_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"edgecolor": "white", "linewidth": 1},
            textprops={"fontsize": 10}
        )
        ax.set_title("Risk Level Breakdown", fontsize=12)
        ax.axis("equal")

        buf = io.BytesIO()
        fig_pie.savefig(buf, format="png")
        buf.seek(0)

        st.pyplot(fig_pie)

        st.download_button(
            "⬇ Download Pie Chart",
            buf,
            "risk_distribution.png",
            "image/png"
        )

# ======================================================
# FOOTER
# ======================================================
st.markdown("---")
st.caption("© 2025 | Behavioural Risk Scoring Model for Insider Threats in Private Healthcare")
