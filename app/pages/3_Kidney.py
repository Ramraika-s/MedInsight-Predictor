import sys
from pathlib import Path
_app_dir = Path(__file__).resolve().parent.parent
_root_dir = _app_dir.parent
if str(_app_dir) not in sys.path: sys.path.insert(0, str(_app_dir))
if str(_root_dir) not in sys.path: sys.path.insert(0, str(_root_dir))
import streamlit as st
from ui_components import inject_custom_css, render_header, init_session_state
from core_logic import execute_diagnostic_run, render_dashboard
from config import DISEASE_CONFIG, KIDNEY_CATEGORICAL_MAP

DISEASE_KEY = "kidney"

if "processing" not in st.session_state:
    st.session_state.processing = False

def start_processing():
    st.session_state.processing = True

cfg = DISEASE_CONFIG[DISEASE_KEY]

inject_custom_css()
init_session_state(DISEASE_KEY)

render_header(
    "Chronic Kidney Disease",
    "Comprehensive 24-feature screening covering blood chemistry, urinalysis, "
    "and comorbidity indicators from the UCI CKD dataset."
)

with st.container(border=False):
    st.markdown("### 📋 Patient Parameters")

    tab1, tab2, tab3 = st.tabs(["🩸 Blood & Chemistry", "🔬 Urinalysis", "🏥 Clinical Indicators"])

    with tab1:
        col1, col2, col3 = st.columns(3)
        with col1:
            bgr = st.number_input("Blood Glucose Random (mg/dl)", value=120, step=1)
            bu = st.number_input("Blood Urea (mg/dl)", value=40.0, step=0.5)
            sc = st.number_input("Serum Creatinine (mg/dl)", value=1.2, step=0.1)
        with col2:
            sod = st.number_input("Sodium (mEq/L)", value=138.0, step=0.5)
            pot = st.number_input("Potassium (mEq/L)", value=4.5, step=0.1)
            hemo = st.number_input("Hemoglobin (g/dl)", value=12.5, step=0.1)
        with col3:
            pcv = st.number_input("Packed Cell Volume (%)", value=40, step=1)
            wc = st.number_input("White Blood Cells (cells/cumm)", value=8000, step=100)
            rc = st.number_input("Red Blood Cells (millions/cmm)", value=4.5, step=0.1)

    with tab2:
        col4, col5 = st.columns(2)
        with col4:
            sg = st.selectbox("Specific Gravity", options=[1.005, 1.010, 1.015, 1.020, 1.025], index=3)
            al = st.selectbox("Albumin (0-5)", options=[0, 1, 2, 3, 4, 5], index=0)
            su = st.selectbox("Sugar (0-5)", options=[0, 1, 2, 3, 4, 5], index=0)
            rbc = st.selectbox("Red Blood Cells", options=["normal", "abnormal"], index=0)
        with col5:
            pc = st.selectbox("Pus Cell", options=["normal", "abnormal"], index=0)
            pcc = st.selectbox("Pus Cell Clumps", options=["notpresent", "present"], index=0)
            ba = st.selectbox("Bacteria", options=["notpresent", "present"], index=0)

    with tab3:
        col6, col7 = st.columns(2)
        with col6:
            age = st.number_input("Age (years)", value=50, step=1, key="k_age")
            bp = st.number_input("Blood Pressure (mm/Hg)", value=80, step=1, key="k_bp")
            htn = st.selectbox("Hypertension", options=["no", "yes"], index=0)
            dm = st.selectbox("Diabetes Mellitus", options=["no", "yes"], index=0)
        with col7:
            cad = st.selectbox("Coronary Artery Disease", options=["no", "yes"], index=0)
            appet = st.selectbox("Appetite", options=["good", "poor"], index=0)
            pe = st.selectbox("Pedal Edema", options=["no", "yes"], index=0)
            ane = st.selectbox("Anemia", options=["no", "yes"], index=0)

    input_dict = {
        "age": float(age),
        "bp": float(bp),
        "sg": float(sg),
        "al": float(al),
        "su": float(su),
        "rbc": float(KIDNEY_CATEGORICAL_MAP["rbc"][rbc]),
        "pc": float(KIDNEY_CATEGORICAL_MAP["pc"][pc]),
        "pcc": float(KIDNEY_CATEGORICAL_MAP["pcc"][pcc]),
        "ba": float(KIDNEY_CATEGORICAL_MAP["ba"][ba]),
        "bgr": float(bgr),
        "bu": float(bu),
        "sc": float(sc),
        "sod": float(sod),
        "pot": float(pot),
        "hemo": float(hemo),
        "pcv": float(pcv),
        "wc": float(wc),
        "rc": float(rc),
        "htn": float(KIDNEY_CATEGORICAL_MAP["htn"][htn]),
        "dm": float(KIDNEY_CATEGORICAL_MAP["dm"][dm]),
        "cad": float(KIDNEY_CATEGORICAL_MAP["cad"][cad]),
        "appet": float(KIDNEY_CATEGORICAL_MAP["appet"][appet]),
        "pe": float(KIDNEY_CATEGORICAL_MAP["pe"][pe]),
        "ane": float(KIDNEY_CATEGORICAL_MAP["ane"][ane]),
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
    st.button("🔬 Analyze Kidney Disease Risk", type="primary", width="stretch", disabled=is_disabled, on_click=start_processing)

    if st.session_state.processing:
        display_dict = {
            "Age (years)": float(age),
            "Blood Pressure (mm/Hg)": float(bp),
            "Specific Gravity": float(sg),
            "Albumin": float(al),
            "Sugar": float(su),
            "Red Blood Cells": rbc,
            "Pus Cell": pc,
            "Pus Cell Clumps": pcc,
            "Bacteria": ba,
            "Blood Glucose Random (mg/dl)": float(bgr),
            "Blood Urea (mg/dl)": float(bu),
            "Serum Creatinine (mg/dl)": float(sc),
            "Sodium (mEq/L)": float(sod),
            "Potassium (mEq/L)": float(pot),
            "Hemoglobin (g/dl)": float(hemo),
            "Packed Cell Volume (%)": float(pcv),
            "White Blood Cells (cells/cumm)": float(wc),
            "Red Blood Cells (millions/cmm)": float(rc),
            "Hypertension": htn,
            "Diabetes Mellitus": dm,
            "Coronary Artery Disease": cad,
            "Appetite": appet,
            "Pedal Edema": pe,
            "Anemia": ane,
        }
        execute_diagnostic_run(DISEASE_KEY, input_dict, display_dict)
        st.session_state.processing = False
        st.rerun()

render_dashboard(DISEASE_KEY)
