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

DISEASE_KEY = "diabetes"

if "processing" not in st.session_state:
    st.session_state.processing = False

def start_processing():
    st.session_state.processing = True

cfg = DISEASE_CONFIG[DISEASE_KEY]

inject_custom_css()
init_session_state(DISEASE_KEY)

render_header(
    "Diabetes",
    "Risk screening based on 8 diagnostic parameters from the Pima Indians Diabetes dataset. "
    "Evaluates glucose tolerance, insulin resistance, and metabolic indicators."
)

with st.container(border=False):
    st.markdown("### 📋 Patient Parameters")

    tab1, tab2 = st.tabs(["👤 Demographics & Vitals", "🧪 Biomarkers"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input("Age (years)", value=33, step=1)
            bmi = st.number_input("BMI (kg/m²)", value=25.0, step=0.1)
        with col2:
            blood_pressure = st.number_input("Blood Pressure (mm Hg)", value=70, step=1)
            pregnancies = st.number_input("Pregnancies", value=1, step=1)

    with tab2:
        col3, col4 = st.columns(2)
        with col3:
            glucose = st.number_input("Glucose (mg/dl)", value=120, step=1)
            insulin = st.number_input("Insulin (mu U/ml)", value=80, step=1)
        with col4:
            skin_thickness = st.number_input("Skin Thickness (mm)", value=20, step=1)
            dpf = st.number_input("Diabetes Pedigree Function", value=0.5, step=0.01)

    input_dict = {
        "Pregnancies": float(pregnancies),
        "Glucose": float(glucose),
        "BloodPressure": float(blood_pressure),
        "SkinThickness": float(skin_thickness),
        "Insulin": float(insulin),
        "BMI": float(bmi),
        "DiabetesPedigreeFunction": float(dpf),
        "Age": float(age),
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
    st.button("🔬 Analyze Diabetes Risk", type="primary", width="stretch", disabled=is_disabled, on_click=start_processing)

    if st.session_state.processing:
        display_dict = {
            "Pregnancies": float(pregnancies),
            "Glucose (mg/dl)": float(glucose),
            "Blood Pressure (mm Hg)": float(blood_pressure),
            "Skin Thickness (mm)": float(skin_thickness),
            "Insulin (mu U/ml)": float(insulin),
            "BMI (kg/m²)": float(bmi),
            "Diabetes Pedigree Function": float(dpf),
            "Age (years)": float(age),
        }
        execute_diagnostic_run(DISEASE_KEY, input_dict, display_dict)
        st.session_state.processing = False
        st.rerun()

render_dashboard(DISEASE_KEY)
