import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from ui_components import inject_custom_css

st.set_page_config(
    page_title="MedInsight Predictor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()

st.markdown("""
<div class="main-header">
    <h1>🏥 MedInsight Predictor</h1>
    <p>Privacy-First Multi-Disease Diagnostic Screening with Explainable AI</p>
    <div style="margin-top: 0.8rem; display: flex; gap: 0.5rem; justify-content: center; flex-wrap: wrap;">
        <span style="background: rgba(0,212,170,0.15); color: #00D4AA; padding: 0.25rem 0.7rem; 
                     border-radius: 20px; font-size: 0.75rem; font-weight: 600; border: 1px solid rgba(0,212,170,0.3);">
            ✅ Calibrated Probabilities
        </span>
        <span style="background: rgba(0,180,216,0.15); color: #00B4D8; padding: 0.25rem 0.7rem; 
                     border-radius: 20px; font-size: 0.75rem; font-weight: 600; border: 1px solid rgba(0,180,216,0.3);">
            🔒 100% Offline
        </span>
        <span style="background: rgba(245,158,11,0.15); color: #F59E0B; padding: 0.25rem 0.7rem; 
                     border-radius: 20px; font-size: 0.75rem; font-weight: 600; border: 1px solid rgba(245,158,11,0.3);">
            F2-Optimized Thresholds
        </span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="disease-card">
        <h3>🫀 Cardiovascular Disease</h3>
        <p>Screening based on 13 clinical parameters including blood pressure,
        cholesterol, and exercise response indicators.</p>
        <span class="model-badge">Random Forest · 300 Trees</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="disease-card">
        <h3>🩸 Diabetes</h3>
        <p>Pima Indians-derived screening analyzing glucose tolerance, insulin
        levels, BMI, and hereditary diabetes pedigree.</p>
        <span class="model-badge">XGBoost · Gradient Boosted</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col3, col4, col5 = st.columns(3)

with col3:
    st.markdown("""
    <div class="disease-card">
        <h3>🫘 Chronic Kidney Disease</h3>
        <p>Comprehensive 24-feature screening covering blood chemistry,
        urinalysis, and comorbidity indicators.</p>
        <span class="model-badge">Random Forest · 300 Trees</span>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="disease-card">
        <h3>🫁 Liver Disease</h3>
        <p>Indian Liver Patient screening using enzyme levels, bilirubin,
        protein ratios, and demographic factors.</p>
        <span class="model-badge">Random Forest · 300 Trees</span>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="disease-card">
        <h3>🎀 Breast Cancer</h3>
        <p>Wisconsin Diagnostic screening analyzing 30 cell nucleus features
        from fine needle aspirate imaging.</p>
        <span class="model-badge">XGBoost · Gradient Boosted</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

st.markdown("""
<div style="text-align: center; padding: 1rem;">
    <p style="color: #64748B; font-size: 0.85rem;">
        👈 Select a disease screening module from the sidebar to begin analysis
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

arch_col1, arch_col2, arch_col3, arch_col4 = st.columns(4)

with arch_col1:
    st.markdown("""
    <div class="disease-card" style="text-align: center;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">🧠</div>
        <h3 style="font-size: 0.95rem;">ML Inference</h3>
        <p>Scikit-Learn & XGBoost optimized for high-recall medical screening</p>
    </div>
    """, unsafe_allow_html=True)

with arch_col2:
    st.markdown("""
    <div class="disease-card" style="text-align: center;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">🔍</div>
        <h3 style="font-size: 0.95rem;">SHAP Explainability</h3>
        <p>TreeExplainer-driven feature impact analysis for every prediction</p>
    </div>
    """, unsafe_allow_html=True)

with arch_col3:
    st.markdown("""
    <div class="disease-card" style="text-align: center;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">🔒</div>
        <h3 style="font-size: 0.95rem;">Private Local LLM</h3>
        <p>Phi-3-mini GGUF running fully offline for clinical summarization</p>
    </div>
    """, unsafe_allow_html=True)

with arch_col4:
    st.markdown("""
    <div class="disease-card" style="text-align: center;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">📄</div>
        <h3 style="font-size: 0.95rem;">PDF Reporting</h3>
        <p>FPDF2-generated clinical reports with embedded SHAP visualizations</p>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem 0;">
    <div style="font-size: 1.4rem; font-weight: 700; background: linear-gradient(135deg, #00D4AA, #00B4D8);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        MedInsight
    </div>
    <div style="color: #64748B; font-size: 0.75rem; margin-top: 0.3rem;">
        v2.0 · Calibrated · Privacy-First
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style="color: #64748B; font-size: 0.75rem; padding: 0.5rem; text-align: center;">
    ⚕️ For screening purposes only<br>
    Not a substitute for medical advice
</div>
""", unsafe_allow_html=True)
