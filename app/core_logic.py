import streamlit as st
from config import DISEASE_CONFIG
from engine.predictor import predict, load_model
from engine.explainer import (
    compute_shap_values, generate_waterfall_plot,
    generate_force_plot, generate_summary_bar_plot, get_top_features
)
from engine.llm_summarizer import generate_clinical_summary
from engine.report_generator import generate_report
from engine.validators import validate_inputs
from ui_components import (
    store_results, get_results, render_risk_gauge,
    render_top_features_table, render_shap_section,
    render_summary_section, render_download_button,
    render_history_timeline, render_scenario_comparison
)

def execute_diagnostic_run(disease_key: str, input_dict: dict, display_dict: dict = None):
    """
    Executes the full diagnostic pipeline: Validation -> ML Prediction -> SHAP -> LLM Summary -> PDF Report.
    Stores the results in st.session_state.
    """
    if display_dict is None:
        display_dict = input_dict
    cfg = DISEASE_CONFIG[disease_key]

    # Clinical boundary validation gate
    errors, warnings = validate_inputs(disease_key, input_dict)
    
    if errors:
        for e in errors:
            st.error(e)
        st.error("❌ Prediction blocked due to biologically impossible input values. Please correct the values above.")
        st.stop()
    
    if warnings:
        for w in warnings:
            st.warning(w)
    
    with st.spinner("Running diagnostic analysis..."):
        prediction, probability, X_scaled = predict(disease_key, input_dict)

        model, _ = load_model(disease_key)
        explanation = compute_shap_values(model, X_scaled, cfg["features"])
        shap_buf = generate_waterfall_plot(explanation)
        force_buf = generate_force_plot(explanation)
        bar_buf = generate_summary_bar_plot(explanation)
        top_features = get_top_features(explanation, n=5)

        summary = generate_clinical_summary(disease_key, probability, top_features, display_dict)

        try:
            pdf_bytes = generate_report(
                disease_key, display_dict, probability, prediction, shap_buf, summary
            )
        except Exception as e:
            print(f"PDF generation failed: {e}")
            pdf_bytes = None

        store_results(
            disease_key, prediction, probability, shap_buf,
            top_features, summary, pdf_bytes, display_dict,
            force_buf=force_buf, bar_buf=bar_buf
        )

def render_dashboard(disease_key: str):
    """
    Renders the standardized results dashboard if a prediction exists in the session state.
    """
    results = get_results(disease_key)

    if results["prediction"] is not None:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("<h3 style='color: #00D4AA; margin-bottom: 1rem;'>🧬 Diagnostic Results Dashboard</h3>", unsafe_allow_html=True)
            
            # Row 1: Computed Risk Probability
            render_risk_gauge(results["probability"], results["prediction"])

            st.markdown("<br>", unsafe_allow_html=True)
            
            # Row 2: Top Contributing Factors
            st.subheader("📊 Top Contributing Factors", anchor=False)
            if results["top_features"]:
                render_top_features_table(results["top_features"])

            st.markdown("---")
            st.subheader("🔍 SHAP Feature Impact Analysis", anchor=False)
            render_shap_section(
                results["shap_buf"],
                force_buf=results.get("force_buf"),
                bar_buf=results.get("bar_buf")
            )

            st.markdown("---")
            st.subheader("📝 Clinical Summary", anchor=False)
            render_summary_section(results["summary"])

            st.markdown("<br>", unsafe_allow_html=True)
            render_download_button(results["pdf_bytes"], disease_key)

        # History and Comparison sections (outside main results container)
        render_history_timeline(disease_key)
        render_scenario_comparison(disease_key)

