import sys
from pathlib import Path
_app_dir = Path(__file__).resolve().parent.parent
_root_dir = _app_dir.parent
if str(_app_dir) not in sys.path: sys.path.insert(0, str(_app_dir))
if str(_root_dir) not in sys.path: sys.path.insert(0, str(_root_dir))
import streamlit as st
from ui_components import inject_custom_css, render_header, init_session_state
from core_logic import execute_diagnostic_run, render_dashboard
from config import DISEASE_CONFIG, LIVER_GENDER_MAP

DISEASE_KEY = "liver"

if "processing" not in st.session_state:
    st.session_state.processing = False

def start_processing():
    st.session_state.processing = True

cfg = DISEASE_CONFIG[DISEASE_KEY]

inject_custom_css()
init_session_state(DISEASE_KEY)

render_header(
    "Liver Disease",
    "Screening based on 10 clinical parameters from the Indian Liver Patient Dataset. "
    "Evaluates enzyme levels, bilirubin, protein ratios, and demographic factors."
)

with st.container(border=False):
    st.markdown("### 📋 Patient Parameters")

    tab1, tab2, tab3 = st.tabs(["👤 Demographics", "🧪 Enzyme Levels", "🩸 Bilirubin & Proteins"])

    with tab1:
        col1_1, col1_2 = st.columns(2)
        with col1_1:
            age = st.number_input("Age (years)", value=45, step=1, key="l_age")
        with col1_2:
            gender = st.selectbox("Gender", options=["Male", "Female"], index=0)

    with tab2:
        col2_1, col2_2, col2_3 = st.columns(3)
        with col2_1:
            alk_phos = st.number_input("Alkaline Phosphotase (IU/L)", value=200, step=10)
        with col2_2:
            alt = st.number_input("Alamine Aminotransferase (IU/L)", value=25, step=1)
        with col2_3:
            ast = st.number_input("Aspartate Aminotransferase (IU/L)", value=30, step=1)

    with tab3:
        col3_1, col3_2 = st.columns(2)
        with col3_1:
            total_bilirubin = st.number_input("Total Bilirubin (mg/dl)", value=1.0, step=0.1)
            direct_bilirubin = st.number_input("Direct Bilirubin (mg/dl)", value=0.3, step=0.1)
            total_proteins = st.number_input("Total Proteins (g/dl)", value=6.5, step=0.1)
        with col3_2:
            albumin = st.number_input("Albumin (g/dl)", value=3.0, step=0.1)
            ag_ratio = st.number_input("Albumin/Globulin Ratio", value=1.0, step=0.01)

    input_dict = {
        "Age": float(age),
        "Gender": float(LIVER_GENDER_MAP[gender]),
        "Total_Bilirubin": float(total_bilirubin),
        "Direct_Bilirubin": float(direct_bilirubin),
        "Alkaline_Phosphotase": float(alk_phos),
        "Alamine_Aminotransferase": float(alt),
        "Aspartate_Aminotransferase": float(ast),
        "Total_Protiens": float(total_proteins),
        "Albumin": float(albumin),
        "Albumin_and_Globulin_Ratio": float(ag_ratio),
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
    st.button("🔬 Analyze Liver Disease Risk", type="primary", width="stretch", disabled=is_disabled, on_click=start_processing)

    if st.session_state.processing:
        display_dict = {
            "Age (years)": float(age),
            "Gender": gender,
            "Total Bilirubin (mg/dl)": float(total_bilirubin),
            "Direct Bilirubin (mg/dl)": float(direct_bilirubin),
            "Alkaline Phosphotase (IU/L)": float(alk_phos),
            "Alamine Aminotransferase (IU/L)": float(alt),
            "Aspartate Aminotransferase (IU/L)": float(ast),
            "Total Proteins (g/dl)": float(total_proteins),
            "Albumin (g/dl)": float(albumin),
            "Albumin/Globulin Ratio": float(ag_ratio),
        }
        execute_diagnostic_run(DISEASE_KEY, input_dict, display_dict)
        st.session_state.processing = False
        st.rerun()

render_dashboard(DISEASE_KEY)
