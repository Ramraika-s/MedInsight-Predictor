import streamlit as st
from PIL import Image
import io


def inject_custom_css():
    st.markdown("""
    <style>
        /* Hide Streamlit default components */
        [data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
        [data-testid="stStatusWidget"] { display: none !important; }
        
        @keyframes float {
            0% { transform: translateY(0px); }
            50% { transform: translateY(-5px); }
            100% { transform: translateY(0px); }
        }
        
        @keyframes glow {
            0% { box-shadow: 0 0 5px rgba(0, 212, 170, 0.2); }
            50% { box-shadow: 0 0 20px rgba(0, 212, 170, 0.6); }
            100% { box-shadow: 0 0 5px rgba(0, 212, 170, 0.2); }
        }

        html, body, [class*="css"] {
            font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }

        .main-header {
            background: linear-gradient(135deg, rgba(10,46,42,0.8) 0%, rgba(14,17,23,0.9) 50%, rgba(26,14,46,0.8) 100%);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            padding: 2.5rem 2rem;
            border-radius: 16px;
            margin-bottom: 2rem;
            border: 1px solid rgba(0, 212, 170, 0.2);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
            animation: float 6s ease-in-out infinite;
        }

        .main-header h1 {
            font-size: 2.2rem;
            font-weight: 800;
            margin: 0;
            letter-spacing: -0.5px;
        }

        .gradient-text {
            background: linear-gradient(135deg, #00D4AA, #00B4D8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .main-header p {
            color: #94A3B8;
            font-size: 1.05rem;
            margin-top: 0.5rem;
            font-weight: 400;
        }

        .risk-card {
            background: rgba(26, 31, 46, 0.6);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        }

        .risk-value {
            font-size: 3.5rem;
            font-weight: 800;
            margin: 0.5rem 0;
            letter-spacing: -1px;
        }

        .risk-high { color: #EF4444; text-shadow: 0 0 15px rgba(239, 68, 68, 0.4); }
        .risk-moderate { color: #F59E0B; text-shadow: 0 0 15px rgba(245, 158, 11, 0.4); }
        .risk-low { color: #00D4AA; text-shadow: 0 0 15px rgba(0, 212, 170, 0.4); }

        .risk-label {
            font-size: 1.1rem;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
            padding: 0.4rem 1.2rem;
            border-radius: 20px;
            display: inline-block;
            margin-top: 0.5rem;
        }

        .risk-label-high {
            background: rgba(239, 68, 68, 0.15);
            color: #EF4444;
            border: 1px solid rgba(239, 68, 68, 0.4);
            animation: glow 3s infinite;
        }

        .risk-label-moderate {
            background: rgba(245, 158, 11, 0.15);
            color: #F59E0B;
            border: 1px solid rgba(245, 158, 11, 0.4);
        }

        .risk-label-low {
            background: rgba(0, 212, 170, 0.15);
            color: #00D4AA;
            border: 1px solid rgba(0, 212, 170, 0.4);
        }

        .summary-box {
            background: rgba(21, 25, 42, 0.7);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(0, 212, 170, 0.15);
            border-radius: 12px;
            padding: 1.5rem;
            margin-top: 1rem;
            line-height: 1.8;
            color: #E2E8F0;
            font-size: 0.95rem;
        }

        .feature-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            margin-top: 0.5rem;
            border-radius: 8px;
            overflow: hidden;
            border: 1px solid rgba(255,255,255,0.05);
        }

        .feature-table th {
            background: rgba(0, 212, 170, 0.12);
            color: #00D4AA;
            padding: 0.8rem 1rem;
            text-align: left;
            font-size: 0.9rem;
            font-weight: 700;
        }

        .feature-table td {
            padding: 0.7rem 1rem;
            border-bottom: 1px solid rgba(255,255,255,0.04);
            font-size: 0.9rem;
            color: #F8FAFC;
            background: rgba(255,255,255,0.01);
        }

        .impact-positive { color: #EF4444; font-weight: 700; }
        .impact-negative { color: #00D4AA; font-weight: 700; }

        .disease-card {
            background: linear-gradient(135deg, rgba(26,31,46,0.8) 0%, rgba(14,17,23,0.9) 100%);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 16px;
            padding: 1.8rem;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            height: 100%;
            position: relative;
            overflow: hidden;
        }

        .disease-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, transparent, #00D4AA, transparent);
            opacity: 0;
            transition: opacity 0.4s ease;
        }

        .disease-card:hover {
            border-color: rgba(0, 212, 170, 0.4);
            box-shadow: 0 10px 30px rgba(0, 212, 170, 0.15);
            transform: translateY(-5px) scale(1.02);
        }

        .disease-card:hover::before {
            opacity: 1;
        }

        .disease-card h3 {
            color: #00D4AA;
            font-size: 1.2rem;
            font-weight: 700;
            margin-bottom: 0.6rem;
        }

        .disease-card p {
            color: #94A3B8;
            font-size: 0.9rem;
            line-height: 1.6;
        }

        .disease-card .model-badge {
            display: inline-block;
            background: rgba(0, 180, 216, 0.15);
            color: #00B4D8;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 600;
            margin-top: 0.8rem;
            border: 1px solid rgba(0, 180, 216, 0.2);
        }

        /* Streamlit Input Overrides */
        div[data-baseweb="input"], div[data-baseweb="select"] {
            border-radius: 8px !important;
            transition: all 0.2s ease !important;
        }
        
        div[data-baseweb="input"]:focus-within, div[data-baseweb="select"]:focus-within {
            box-shadow: 0 0 0 2px rgba(0, 212, 170, 0.3) !important;
        }

        .stDownloadButton > button {
            background: linear-gradient(135deg, #00D4AA, #00B4D8) !important;
            color: #0E1117 !important;
            font-weight: 700 !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.7rem 2.5rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(0, 212, 170, 0.2) !important;
        }

        .stDownloadButton > button:hover {
            box-shadow: 0 6px 25px rgba(0, 212, 170, 0.4) !important;
            transform: translateY(-2px) !important;
        }

        .stSpinner > div {
            border-top-color: #00D4AA !important;
        }
        
        /* Button overrides */
        div[data-testid="stFormSubmitButton"] > button,
        div[data-testid="stBaseButton-secondary"] > button,
        div[data-testid="stButton"] > button {
            border-radius: 10px !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
        }
    </style>
    """, unsafe_allow_html=True)


def render_header(disease_name, description):
    st.markdown(f"""
    <div class="main-header">
        <h1>🏥 <span class="gradient-text">{disease_name} Screening</span></h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def render_risk_gauge(probability, prediction):
    risk_pct = probability * 100

    if probability >= 0.7:
        risk_class = "high"
        risk_label = "HIGH RISK"
    elif probability >= 0.4:
        risk_class = "moderate"
        risk_label = "MODERATE RISK"
    else:
        risk_class = "low"
        risk_label = "LOW RISK"

    verdict = "⚠️ Disease Indicators Detected" if prediction == 1 else "✅ No Disease Indicators"

    st.markdown(f"""
    <div class="risk-card">
        <div style="color: #94A3B8; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px;">
            Computed Risk Probability
        </div>
        <div class="risk-value risk-{risk_class}">{risk_pct:.1f}%</div>
        <div class="risk-label risk-label-{risk_class}">{risk_label}</div>
        <div style="margin-top: 1rem; color: #E2E8F0; font-size: 1rem;">{verdict}</div>
    </div>
    """, unsafe_allow_html=True)


def render_top_features_table(top_features):
    rows = ""
    for name, value in top_features:
        impact_class = "impact-positive" if value > 0 else "impact-negative"
        direction = "↑ Increases Risk" if value > 0 else "↓ Decreases Risk"
        rows += f"""<tr>
    <td>{name}</td>
    <td class="{impact_class}">{direction}</td>
    <td class="{impact_class}">{abs(value):.4f}</td>
</tr>"""

    st.markdown(f"""
    <table class="feature-table">
        <thead>
            <tr>
                <th>Feature</th>
                <th>Direction</th>
                <th>Impact Magnitude</th>
            </tr>
        </thead>
        <tbody>{rows}</tbody>
    </table>
    """, unsafe_allow_html=True)


def render_shap_section(shap_buf, force_buf=None, bar_buf=None):
    """Renders SHAP plots in a tabbed panel for multi-visualization diagnostics."""
    available_tabs = []
    available_bufs = []

    if shap_buf is not None:
        available_tabs.append("📊 Waterfall Plot")
        available_bufs.append(shap_buf)
    if force_buf is not None:
        available_tabs.append("⚡ Force Plot")
        available_bufs.append(force_buf)
    if bar_buf is not None:
        available_tabs.append("📈 Feature Importance")
        available_bufs.append(bar_buf)

    if not available_tabs:
        st.info("SHAP visualizations could not be generated for this prediction.")
        return

    tabs = st.tabs(available_tabs)
    for tab, buf in zip(tabs, available_bufs):
        with tab:
            buf.seek(0)
            with Image.open(buf) as img:
                st.image(img.copy(), width="stretch")


def render_summary_section(summary):
    """Renders clinical summary. Supports both structured JSON and plain text."""
    if not summary:
        return

    # Try to parse as structured JSON summary
    parsed = None
    if isinstance(summary, str):
        try:
            import json
            parsed = json.loads(summary)
        except (json.JSONDecodeError, ValueError):
            parsed = None

    if parsed and isinstance(parsed, dict) and "risk_statement" in parsed:
        # Render structured summary as sectioned cards
        risk_level = parsed.get("risk_level", "UNKNOWN")
        if risk_level == "HIGH":
            level_color = "#EF4444"
        elif risk_level == "MODERATE":
            level_color = "#F59E0B"
        else:
            level_color = "#00D4AA"

        st.markdown(f"""
        <div class="summary-box" style="border-left: 3px solid {level_color};">
            <div style="color: {level_color}; font-weight: 700; font-size: 0.85rem; 
                        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.5rem;">
                Risk Assessment
            </div>
            <div style="color: #E2E8F0; margin-bottom: 1rem;">
                {parsed.get('risk_statement', '')}
            </div>
            <div style="color: #00D4AA; font-weight: 700; font-size: 0.85rem; 
                        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.5rem;">
                Key Contributing Factors
            </div>
            <div style="color: #E2E8F0; margin-bottom: 1rem;">
                {parsed.get('key_factors', '')}
            </div>
            <div style="color: #00B4D8; font-weight: 700; font-size: 0.85rem; 
                        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.5rem;">
                Recommended Follow-Up
            </div>
            <div style="color: #E2E8F0; margin-bottom: 1rem;">
                {parsed.get('recommendations', '')}
            </div>
            <div style="color: #64748B; font-size: 0.8rem; font-style: italic; 
                        border-top: 1px solid rgba(255,255,255,0.05); padding-top: 0.8rem;">
                {parsed.get('disclaimer', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Fallback: plain text rendering
        formatted = summary.replace("\n", "<br>")
        st.markdown(f'<div class="summary-box">{formatted}</div>', unsafe_allow_html=True)


def render_download_button(pdf_bytes, disease):
    if pdf_bytes is not None:
        st.download_button(
            label="📥 Download Clinical Report (PDF)",
            data=pdf_bytes,
            file_name=f"medinsight_{disease}_report.pdf",
            mime="application/pdf",
            key=f"download_{disease}",
        )


def init_session_state(disease_key):
    defaults = {
        f"{disease_key}_prediction": None,
        f"{disease_key}_probability": None,
        f"{disease_key}_shap_buf": None,
        f"{disease_key}_force_buf": None,
        f"{disease_key}_bar_buf": None,
        f"{disease_key}_top_features": None,
        f"{disease_key}_summary": None,
        f"{disease_key}_pdf_bytes": None,
        f"{disease_key}_inputs": None,
        f"{disease_key}_history": [],
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def store_results(disease_key, prediction, probability, shap_buf, top_features, summary, pdf_bytes, inputs, force_buf=None, bar_buf=None):
    st.session_state[f"{disease_key}_prediction"] = prediction
    st.session_state[f"{disease_key}_probability"] = probability
    st.session_state[f"{disease_key}_shap_buf"] = shap_buf
    st.session_state[f"{disease_key}_force_buf"] = force_buf
    st.session_state[f"{disease_key}_bar_buf"] = bar_buf
    st.session_state[f"{disease_key}_top_features"] = top_features
    st.session_state[f"{disease_key}_summary"] = summary
    st.session_state[f"{disease_key}_pdf_bytes"] = pdf_bytes
    st.session_state[f"{disease_key}_inputs"] = inputs

    # Append to history ring buffer (max 10 entries, no heavy buffers)
    from datetime import datetime
    history_key = f"{disease_key}_history"
    if history_key not in st.session_state:
        st.session_state[history_key] = []
    st.session_state[history_key].append({
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "inputs": dict(inputs),
        "probability": probability,
        "prediction": prediction,
        "top_features": list(top_features) if top_features else [],
    })
    # Cap at 10 entries
    st.session_state[history_key] = st.session_state[history_key][-10:]


def get_results(disease_key):
    return {
        "prediction": st.session_state.get(f"{disease_key}_prediction"),
        "probability": st.session_state.get(f"{disease_key}_probability"),
        "shap_buf": st.session_state.get(f"{disease_key}_shap_buf"),
        "force_buf": st.session_state.get(f"{disease_key}_force_buf"),
        "bar_buf": st.session_state.get(f"{disease_key}_bar_buf"),
        "top_features": st.session_state.get(f"{disease_key}_top_features"),
        "summary": st.session_state.get(f"{disease_key}_summary"),
        "pdf_bytes": st.session_state.get(f"{disease_key}_pdf_bytes"),
        "inputs": st.session_state.get(f"{disease_key}_inputs"),
    }


def render_history_timeline(disease_key):
    """Renders a scrollable timeline of past predictions."""
    history = st.session_state.get(f"{disease_key}_history", [])
    if len(history) <= 1:
        return

    st.markdown("#### 🕐 Prediction History")
    
    cols = st.columns(min(len(history), 5))
    for i, entry in enumerate(reversed(history[:5])):
        run_num = len(history) - i
        prob = entry["probability"]
        risk_pct = prob * 100
        
        if prob >= 0.7:
            color = "#EF4444"
        elif prob >= 0.4:
            color = "#F59E0B"
        else:
            color = "#00D4AA"
        
        with cols[i]:
            st.markdown(f"""
            <div style="background: rgba(26,31,46,0.6); border-radius: 10px; padding: 0.8rem; 
                        text-align: center; border: 1px solid rgba(255,255,255,0.05);">
                <div style="color: #64748B; font-size: 0.7rem;">Run #{run_num}</div>
                <div style="color: {color}; font-size: 1.4rem; font-weight: 800;">{risk_pct:.1f}%</div>
                <div style="color: #64748B; font-size: 0.65rem;">{entry['timestamp']}</div>
            </div>
            """, unsafe_allow_html=True)


def render_scenario_comparison(disease_key):
    """Side-by-side comparison of two selected scenarios from history."""
    history = st.session_state.get(f"{disease_key}_history", [])
    if len(history) < 2:
        return

    st.markdown("#### 🔄 Scenario Comparison")

    labels = [f"Run #{i+1} — {h['timestamp']} ({h['probability']*100:.1f}%)" for i, h in enumerate(history)]

    comp_col1, comp_col2 = st.columns(2)
    with comp_col1:
        idx_a = st.selectbox("Scenario A", options=range(len(labels)), format_func=lambda i: labels[i],
                             index=max(0, len(labels)-2), key=f"{disease_key}_comp_a")
    with comp_col2:
        idx_b = st.selectbox("Scenario B", options=range(len(labels)), format_func=lambda i: labels[i],
                             index=len(labels)-1, key=f"{disease_key}_comp_b")

    a = history[idx_a]
    b = history[idx_b]

    # Risk comparison
    res_col1, res_col2 = st.columns(2)
    prob_a, prob_b = a["probability"] * 100, b["probability"] * 100
    delta = prob_b - prob_a

    for col, scenario, prob, label in [(res_col1, a, prob_a, "A"), (res_col2, b, prob_b, "B")]:
        color = "#EF4444" if prob >= 70 else "#F59E0B" if prob >= 40 else "#00D4AA"
        with col:
            st.markdown(f"""
            <div style="background: rgba(26,31,46,0.6); border-radius: 12px; padding: 1.2rem; 
                        text-align: center; border: 1px solid rgba(255,255,255,0.06);">
                <div style="color: #94A3B8; font-size: 0.8rem; text-transform: uppercase;">Scenario {label}</div>
                <div style="color: {color}; font-size: 2.2rem; font-weight: 800;">{prob:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)

    # Delta indicator
    delta_color = "#EF4444" if delta > 0 else "#00D4AA" if delta < 0 else "#64748B"
    delta_arrow = "↑" if delta > 0 else "↓" if delta < 0 else "→"
    st.markdown(f"""
    <div style="text-align: center; margin: 0.8rem 0;">
        <span style="color: {delta_color}; font-size: 1.1rem; font-weight: 700;">
            {delta_arrow} {abs(delta):.1f}% change from A → B
        </span>
    </div>
    """, unsafe_allow_html=True)

    # Input differences table
    inputs_a = a.get("inputs", {})
    inputs_b = b.get("inputs", {})
    all_keys = list(dict.fromkeys(list(inputs_a.keys()) + list(inputs_b.keys())))
    
    diff_rows = ""
    for key in all_keys:
        val_a = inputs_a.get(key, "—")
        val_b = inputs_b.get(key, "—")
        try:
            changed = abs(float(val_a) - float(val_b)) > 1e-6
        except (ValueError, TypeError):
            changed = val_a != val_b
        
        if changed:
            diff_rows += f"""
            <tr>
                <td>{key}</td>
                <td style="color: #94A3B8;">{val_a}</td>
                <td style="color: #E2E8F0; font-weight: 600;">{val_b}</td>
            </tr>"""
    
    if diff_rows:
        st.markdown(f"""
        <div style="margin-top: 0.5rem;">
            <div style="color: #94A3B8; font-size: 0.8rem; margin-bottom: 0.4rem;">Changed Parameters:</div>
            <table class="feature-table">
                <thead><tr><th>Parameter</th><th>Scenario A</th><th>Scenario B</th></tr></thead>
                <tbody>{diff_rows}</tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("Both scenarios have identical input parameters.")

