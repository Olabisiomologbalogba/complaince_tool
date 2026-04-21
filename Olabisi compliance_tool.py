import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ==============================================================================
# PROJECT: Data-Protection Compliance Monitoring Tool (UK Fintech Context)
# AUTHOR: Antigravity AI
# DESCRIPTION: A rule-based scoring system for GDPR/DPA 2018 compliance tracking
# ==============================================================================

# --- UI CONFIGURATION & STYLING ---
st.set_page_config(
    page_title="ComplianceMonitor | UK Fintech",
    layout="wide",
    initial_sidebar_state="expanded"
)

def apply_custom_css():
    """
    Applies custom CSS to enhance the UI aesthetics beyond standard Streamlit.
    Focuses on a 'Premium Fintech' feel with HSL-tailored colors and glassmorphism.
    """
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        
        * { font-family: 'Inter', sans-serif; }
        
        .main { background: #f8faff; }
        
        .stMetric {
            background: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border: 1px solid #eef2ff;
        }
        
        .css-1r6slb0 { /* Sidebar background */
            background-color: #0f172a;
        }
        
        .stButton>button {
            background-image: linear-gradient(to right, #4f46e5, #06b6d4);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            transition: transform 0.2s;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
        }

        .compliance-card {
            background: white;
            padding: 25px;
            border-radius: 16px;
            border-left: 5px solid #4f46e5;
            margin-bottom: 20px;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        }

        h1, h2, h3 { color: #1e293b; font-weight: 800; }
        
        .low-risk { color: #10b981; font-weight: 700; }
        .med-risk { color: #f59e0b; font-weight: 700; }
        .high-risk { color: #ef4444; font-weight: 700; }
    </style>
    """, unsafe_allow_html=True)

# --- CORE LOGIC FUNCTIONS ---

def load_rules():
    """
    Academic Note: This function serves as the 'Knowledge Base' for the expert system.
    Rules are derived from GDPR Article 5 (Principles), Article 32 (Security), 
    and Article 35 (DPIA). Weights are assigned based on regulatory impact 
    significance within the UK Fintech (FCA-regulated) environment.
    """
    return {
        "Planning & Requirements": [
            {"id": "lawful_basis", "label": "Lawful basis defined (Art 6)", "weight": 10, "rec": "Ensure Article 6 conditions are documented before processing begins."},
            {"id": "data_min", "label": "Data minimisation applied (Art 5.1c)", "weight": 10, "rec": "Audit data fields to ensure only necessary identifiers are collected."},
            {"id": "privacy_notice", "label": "Privacy notice prepared (Art 13/14)", "weight": 10, "rec": "Draft clear disclosure documentation for data subjects."}
        ],
        "Development & Testing": [
            {"id": "encryption", "label": "Encryption implemented (Art 32)", "weight": 15, "rec": "Apply AES-256 for data at rest and TLS 1.3 for data in transit."},
            {"id": "access_control", "label": "Access control applied (Least Privilege)", "weight": 15, "rec": "Implement Role-Based Access Control (RBAC) across all environments."},
            {"id": "anonymization", "label": "Test data anonymised (Pseudonymisation)", "weight": 10, "rec": "Never use production data for testing; use synthetic or masked data."}
        ],
        "Deployment & Review": [
            {"id": "logging", "label": "Logging & Audit Trails enabled", "weight": 10, "rec": "Configure immutable logs to catch unauthorized access attempts."},
            {"id": "monitoring", "label": "Active Monitoring system active", "weight": 10, "rec": "Set up real-time alerting for data egress anomalies."},
            {"id": "breach_plan", "label": "Breach response plan available (Art 33)", "weight": 10, "rec": "Define clear escalation paths for the 72-hour reporting window."}
        ]
    }

def calculate_score(user_inputs, rules_data):
    """
    Calculates the compliance score using a weighted average model.
    Academic Rationale: A weighted model accounts for the 'hierarchical' nature of
    compliance, where technical security (Encryption) often carries more immediate
    risk than documentation (Privacy Notice) in a Fintech sandbox.
    """
    total_score = 0
    max_score = 100
    missing_controls = []
    
    for stage, rules in rules_data.items():
        for rule in rules:
            rule_id = rule["id"]
            if user_inputs.get(rule_id, False):
                total_score += rule["weight"]
            else:
                missing_controls.append(rule)
                
    return total_score, missing_controls

def classify_risk(score):
    """
    Governance Note: Risk thresholds are calibrated to align with typical 
    Information Security Management Systems (ISMS) like ISO 27001.
    """
    if score >= 80:
        return "Low Risk", "low-risk", "🟢"
    elif score >= 50:
        return "Medium Risk", "med-risk", "🟡"
    else:
        return "High Risk", "high-risk", "🔴"

def generate_recommendations(missing_controls):
    """
    Translates rule deficiencies into actionable governance decisions.
    """
    if not missing_controls:
        return ["All major controls implemented. Maintain periodic auditing."]
    
    return [f"**{ctrl['label']}**: {ctrl['rec']}" for ctrl in missing_controls]

# --- MAIN UI APPLICATION ---

def main():
    apply_custom_css()
    
    # --- HEADER ---
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.title("🛡️ ComplianceMonitor AI")
        st.subheader("Data-Protection Lifecycle Tool | UK Fintech Context")
    with col2:
        st.image("https://img.icons8.com/isometric/512/shield.png", width=120)

    st.markdown("---")

    # --- SIDEBAR & PROJECT INFO ---
    with st.sidebar:
        st.header("Project Metadata")
        project_name = st.text_input("Project Name", value="Horizon-Pay Integration")
        project_ref = st.text_input("DPIA Reference", value="UK-FT-2024-001")
        st.info("This tool monitors adherence to GDPR/UK-DPA 2018 principles across the SDLC.")
        
        st.divider()
        st.markdown("### Guidance")
        st.caption("Select the current stage of your project to evaluate specific controls.")

    # --- INPUT SECTION ---
    rules_data = load_rules()
    user_inputs = {}

    st.markdown("### 📋 Compliance Assessment")
    
    # Segmented stages as tabs for better UX flow
    tab_planning, tab_dev, tab_deploy = st.tabs([
        "1. Planning & Requirements", 
        "2. Development & Testing", 
        "3. Deployment & Review"
    ])

    with tab_planning:
        st.markdown("#### Governance & Foundational Checks")
        for rule in rules_data["Planning & Requirements"]:
            user_inputs[rule["id"]] = st.checkbox(rule["label"], key=rule["id"])

    with tab_dev:
        st.markdown("#### Security & Technical Controls")
        for rule in rules_data["Development & Testing"]:
            user_inputs[rule["id"]] = st.checkbox(rule["label"], key=rule["id"])

    with tab_deploy:
        st.markdown("#### Operational Resiliency")
        for rule in rules_data["Deployment & Review"]:
            user_inputs[rule["id"]] = st.checkbox(rule["label"], key=rule["id"])

    # --- CALCULATION ---
    score, missing = calculate_score(user_inputs, rules_data)
    risk_label, risk_class, icon = classify_risk(score)

    st.markdown("---")
    
    # --- OUTPUT SECTION ---
    st.markdown("### 📊 Compliance Diagnostic")
    
    out_col1, out_col2 = st.columns([0.4, 0.6])

    with out_col1:
        # Gauge Visualisation using Plotly
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Compliance Score (%)", 'font': {'size': 20}},
            gauge = {
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "#4f46e5"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 50], 'color': '#fee2e2'},
                    {'range': [50, 80], 'color': '#fef3c7'},
                    {'range': [80, 100], 'color': '#d1fae5'}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 99}
            }
        ))
        fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: #f8fafc; border-radius:12px;">
            <p style="margin-bottom: 0; font-size: 1.1rem; color: #64748b;">Risk Classification</p>
            <h2 class="{risk_class}">{icon} {risk_label}</h2>
        </div>
        """, unsafe_allow_html=True)

    with out_col2:
        # Per-Stage Bar Chart
        stage_scores = []
        for stage, rules in rules_data.items():
            stage_max = sum(r['weight'] for r in rules)
            stage_actual = sum(r['weight'] for r in rules if user_inputs.get(r['id'], False))
            percentage = (stage_actual / stage_max * 100) if stage_max > 0 else 0
            stage_scores.append({"Stage": stage, "Compliance %": percentage})
        
        df_scores = pd.DataFrame(stage_scores)
        
        st.markdown("#### Stage-wise Benchmarking")
        st.bar_chart(df_scores.set_index("Stage"))
        
        st.markdown("#### 💡 Governance Recommendations")
        recs = generate_recommendations(missing)
        for r in recs:
            st.warning(r)

    # --- DOCUMENTATION EXPORT ---
    st.markdown("---")
    if st.button("Generate Compliance Audit Report (JSON)"):
        report = {
            "Project": project_name,
            "Reference": project_ref,
            "ComplianceScore": f"{score}%",
            "RiskLevel": risk_label,
            "AuditTimestamp": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Deficiencies": [c['label'] for c in missing]
        }
        st.json(report)
        st.success("Report data generated for compliance export.")

    # --- ACADEMIC FOOTNOTE ---
    st.markdown("""
    <div style="margin-top: 50px; padding: 20px; background: #f1f5f9; border-radius: 8px; font-size: 0.85rem; color: #475569;">
        <strong>Academic & Regulatory Disclaimer:</strong><br>
        This prototype implements a deterministic rule engine based on <i>Data Protection by Design and Default</i> (Art 25 GDPR). 
        The scoring algorithm adopts a linear weighting model where High-Impact Security controls (Encryption, Access Control) are prioritized 
        commensurate with fintech operational risk. Decisions supported by this tool aid <i>Data Protection Officer (DPO)</i> oversight 
        but do not replace formal legal assessments or full DPIA documentation required by the ICO (Information Commissioner's Office).
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
