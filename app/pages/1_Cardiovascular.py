import sys
from pathlib import Path
_app_dir = Path(__file__).resolve().parent.parent
_root_dir = _app_dir.parent
if str(_app_dir) not in sys.path: sys.path.insert(0, str(_app_dir))
if str(_root_dir) not in sys.path: sys.path.insert(0, str(_root_dir))
import streamlit as st
from ui_components import inject_custom_css, render_header, init_session_state
from core_logic import execute_diagnostic_run, render_dashboard
from config import DISEASE_CONFIG

DISEASE_KEY = "cardiovascular"

if "processing" not in st.session_state:
    st.session_state.processing = False

def start_processing():
    st.session_state.processing = True

cfg = DISEASE_CONFIG[DISEASE_KEY]

inject_custom_css()
init_session_state(DISEASE_KEY)

render_header(
    "Cardiovascular Disease",
    "Risk screening based on 13 clinical parameters from the Cleveland Heart Disease dataset. "
    "Model analyzes blood pressure, cholesterol, ECG readings, and exercise response."
)

with st.container(border=False):
    st.markdown("### 📋 Patient Parameters")

    tab1, tab2, tab3 = st.tabs(["👤 Demographics", "🩺 Clinical Vitals", "🧪 Biomarkers"])

    with tab1:
        col1_1, col1_2 = st.columns(2)
        with col1_1:
            age = st.number_input("Age (years)", value=55, step=1)
        with col1_2:
            sex = st.selectbox("Sex", options=["Male", "Female"], index=0)

    with tab2:
        col2_1, col2_2 = st.columns(2)
        with col2_1:
            cp = st.selectbox("Chest Pain Type", options=[
                "0 - Typical Angina", "1 - Atypical Angina",
                "2 - Non-anginal Pain", "3 - Asymptomatic"
            ], index=0)
            trestbps = st.number_input("Resting Blood Pressure (mm Hg)", value=130, step=1)
            chol = st.number_input("Serum Cholesterol (mg/dl)", value=240, step=1)
        with col2_2:
            fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", options=["No", "Yes"], index=0)
            restecg = st.selectbox("Resting ECG Results", options=[
                "0 - Normal", "1 - ST-T Abnormality", "2 - LV Hypertrophy"
            ], index=0)
            thalach = st.number_input("Max Heart Rate Achieved", value=150, step=1)

    with tab3:
        col3_1, col3_2 = st.columns(2)
        with col3_1:
            exang = st.selectbox("Exercise Induced Angina", options=["No", "Yes"], index=0)
            oldpeak = st.number_input("ST Depression (oldpeak)", value=1.0, step=0.1)
            slope = st.selectbox("ST Slope", options=[
                "0 - Upsloping", "1 - Flat", "2 - Downsloping"
            ], index=0)
        with col3_2:
            ca = st.selectbox("Major Vessels Colored (0-3)", options=[0, 1, 2, 3], index=0)
            thal = st.selectbox("Thalassemia", options=[
                "1 - Normal", "2 - Fixed Defect", "3 - Reversible Defect"
            ], index=0)

    input_dict = {
        "age": float(age),
        "sex": 1.0 if sex == "Male" else 0.0,
        "cp": float(int(cp[0])),
        "trestbps": float(trestbps),
        "chol": float(chol),
        "fbs": 1.0 if fbs == "Yes" else 0.0,
        "restecg": float(int(restecg[0])),
        "thalach": float(thalach),
        "exang": 1.0 if exang == "Yes" else 0.0,
        "oldpeak": float(oldpeak),
        "slope": float(int(slope[0])),
        "ca": float(ca),
        "thal": float(int(thal[0])),
    }

    from engine.validators import validate_inputs
    errors, warnings = validate_inputs(DISEASE_KEY, input_dict)

    if errors:
        for e in errors:
            st.error(e)
    if warnings:
        for w in warnings:
            st.warning(w)

    st.markdown("<br>", unsafe_allow_html=True)
    is_disabled = bool(errors) or st.session_state.processing
    st.button("🔬 Analyze Cardiovascular Risk", type="primary", width="stretch", disabled=is_disabled, on_click=start_processing)

    if st.session_state.processing:
        display_dict = {
            "Age (years)": float(age),
            "Sex": sex,
            "Chest Pain Type": cp,
            "Resting Blood Pressure (mm Hg)": float(trestbps),
            "Serum Cholesterol (mg/dl)": float(chol),
            "Fasting Blood Sugar > 120 mg/dl": fbs,
            "Resting ECG Results": restecg,
            "Max Heart Rate Achieved": float(thalach),
            "Exercise Induced Angina": exang,
            "ST Depression (oldpeak)": float(oldpeak),
            "ST Slope": slope,
            "Major Vessels Colored": ca,
            "Thalassemia": thal,
        }
        execute_diagnostic_run(DISEASE_KEY, input_dict, display_dict)
        st.session_state.processing = False
        st.rerun()

render_dashboard(DISEASE_KEY)
