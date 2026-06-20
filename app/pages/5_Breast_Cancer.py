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

DISEASE_KEY = "breast_cancer"

if "processing" not in st.session_state:
    st.session_state.processing = False

def start_processing():
    st.session_state.processing = True

cfg = DISEASE_CONFIG[DISEASE_KEY]

inject_custom_css()
init_session_state(DISEASE_KEY)

render_header(
    "Breast Cancer",
    "Screening based on 30 cell nucleus features from fine needle aspirate imaging "
    "(Wisconsin Diagnostic Dataset). Analyzes mean, standard error, and worst-case measurements."
)

with st.container(border=False):
    st.markdown("### 📋 Cell Nucleus Parameters")

    tab1, tab2, tab3 = st.tabs(["📏 Mean Values", "⚠️ Standard Error Values", "📉 Worst Values"])

    with tab1:
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            mean_radius = st.number_input("Mean Radius", value=14.0, step=0.1, key="bc_mr")
            mean_texture = st.number_input("Mean Texture", value=19.0, step=0.1, key="bc_mt")
        with col2:
            mean_perimeter = st.number_input("Mean Perimeter", value=92.0, step=0.5, key="bc_mp")
            mean_area = st.number_input("Mean Area", value=650.0, step=5.0, key="bc_ma")
        with col3:
            mean_smoothness = st.number_input("Mean Smoothness", value=0.10, step=0.001, format="%.4f", key="bc_ms")
            mean_compactness = st.number_input("Mean Compactness", value=0.10, step=0.005, format="%.4f", key="bc_mc")
        with col4:
            mean_concavity = st.number_input("Mean Concavity", value=0.09, step=0.005, format="%.4f", key="bc_mcv")
            mean_concave_points = st.number_input("Mean Concave Pts", value=0.05, step=0.005, format="%.4f", key="bc_mcp")
        with col5:
            mean_symmetry = st.number_input("Mean Symmetry", value=0.18, step=0.005, format="%.4f", key="bc_msy")
            mean_fractal = st.number_input("Mean Fractal Dim", value=0.06, step=0.001, format="%.4f", key="bc_mfd")

    with tab2:
        col6, col7, col8, col9, col10 = st.columns(5)
        with col6:
            se_radius = st.number_input("Radius Error", value=0.4, step=0.05, key="bc_ser")
            se_texture = st.number_input("Texture Error", value=1.2, step=0.1, key="bc_set")
        with col7:
            se_perimeter = st.number_input("Perimeter Error", value=3.0, step=0.1, key="bc_sep")
            se_area = st.number_input("Area Error", value=40.0, step=1.0, key="bc_sea")
        with col8:
            se_smoothness = st.number_input("Smoothness Error", value=0.007, step=0.001, format="%.4f", key="bc_ses")
            se_compactness = st.number_input("Compactness Error", value=0.025, step=0.002, format="%.4f", key="bc_sec")
        with col9:
            se_concavity = st.number_input("Concavity Error", value=0.03, step=0.005, format="%.4f", key="bc_secv")
            se_concave_points = st.number_input("Concave Pts Error", value=0.01, step=0.002, format="%.4f", key="bc_secp")
        with col10:
            se_symmetry = st.number_input("Symmetry Error", value=0.02, step=0.002, format="%.4f", key="bc_sesy")
            se_fractal = st.number_input("Fractal Dim Error", value=0.004, step=0.001, format="%.4f", key="bc_sefd")

    with tab3:
        col11, col12, col13, col14, col15 = st.columns(5)
        with col11:
            worst_radius = st.number_input("Worst Radius", value=16.0, step=0.1, key="bc_wr")
            worst_texture = st.number_input("Worst Texture", value=25.0, step=0.5, key="bc_wt")
        with col12:
            worst_perimeter = st.number_input("Worst Perimeter", value=107.0, step=1.0, key="bc_wp")
            worst_area = st.number_input("Worst Area", value=880.0, step=10.0, key="bc_wa")
        with col13:
            worst_smoothness = st.number_input("Worst Smoothness", value=0.13, step=0.005, format="%.4f", key="bc_ws")
            worst_compactness = st.number_input("Worst Compactness", value=0.25, step=0.01, format="%.4f", key="bc_wc")
        with col14:
            worst_concavity = st.number_input("Worst Concavity", value=0.27, step=0.01, format="%.4f", key="bc_wcv")
            worst_concave_points = st.number_input("Worst Concave Pts", value=0.11, step=0.005, format="%.4f", key="bc_wcp")
        with col15:
            worst_symmetry = st.number_input("Worst Symmetry", value=0.29, step=0.01, format="%.4f", key="bc_wsy")
            worst_fractal = st.number_input("Worst Fractal Dim", value=0.08, step=0.005, format="%.4f", key="bc_wfd")

    input_dict = {
        "mean radius": float(mean_radius),
        "mean texture": float(mean_texture),
        "mean perimeter": float(mean_perimeter),
        "mean area": float(mean_area),
        "mean smoothness": float(mean_smoothness),
        "mean compactness": float(mean_compactness),
        "mean concavity": float(mean_concavity),
        "mean concave points": float(mean_concave_points),
        "mean symmetry": float(mean_symmetry),
        "mean fractal dimension": float(mean_fractal),
        "radius error": float(se_radius),
        "texture error": float(se_texture),
        "perimeter error": float(se_perimeter),
        "area error": float(se_area),
        "smoothness error": float(se_smoothness),
        "compactness error": float(se_compactness),
        "concavity error": float(se_concavity),
        "concave points error": float(se_concave_points),
        "symmetry error": float(se_symmetry),
        "fractal dimension error": float(se_fractal),
        "worst radius": float(worst_radius),
        "worst texture": float(worst_texture),
        "worst perimeter": float(worst_perimeter),
        "worst area": float(worst_area),
        "worst smoothness": float(worst_smoothness),
        "worst compactness": float(worst_compactness),
        "worst concavity": float(worst_concavity),
        "worst concave points": float(worst_concave_points),
        "worst symmetry": float(worst_symmetry),
        "worst fractal dimension": float(worst_fractal),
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
    st.button("🔬 Analyze Breast Cancer Risk", type="primary", width="stretch", disabled=is_disabled, on_click=start_processing)

    if st.session_state.processing:
        display_dict = {
            "Mean Radius": float(mean_radius),
            "Mean Texture": float(mean_texture),
            "Mean Perimeter": float(mean_perimeter),
            "Mean Area": float(mean_area),
            "Mean Smoothness": float(mean_smoothness),
            "Mean Compactness": float(mean_compactness),
            "Mean Concavity": float(mean_concavity),
            "Mean Concave Points": float(mean_concave_points),
            "Mean Symmetry": float(mean_symmetry),
            "Mean Fractal Dimension": float(mean_fractal),
            "Radius Error": float(se_radius),
            "Texture Error": float(se_texture),
            "Perimeter Error": float(se_perimeter),
            "Area Error": float(se_area),
            "Smoothness Error": float(se_smoothness),
            "Compactness Error": float(se_compactness),
            "Concavity Error": float(se_concavity),
            "Concave Points Error": float(se_concave_points),
            "Symmetry Error": float(se_symmetry),
            "Fractal Dimension Error": float(se_fractal),
            "Worst Radius": float(worst_radius),
            "Worst Texture": float(worst_texture),
            "Worst Perimeter": float(worst_perimeter),
            "Worst Area": float(worst_area),
            "Worst Smoothness": float(worst_smoothness),
            "Worst Compactness": float(worst_compactness),
            "Worst Concavity": float(worst_concavity),
            "Worst Concave Points": float(worst_concave_points),
            "Worst Symmetry": float(worst_symmetry),
            "Worst Fractal Dimension": float(worst_fractal),
        }
        execute_diagnostic_run(DISEASE_KEY, input_dict, display_dict)
        st.session_state.processing = False
        st.rerun()

render_dashboard(DISEASE_KEY)
