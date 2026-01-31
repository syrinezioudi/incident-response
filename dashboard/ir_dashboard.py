import json
import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px

# Page config with custom theme
st.set_page_config(
    page_title="SOC Command Center",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "SOC Incident Response & Playbook Engine - Advanced Security Operations Dashboard"
    }
)

# Custom CSS for stunning design with animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f1419 100%);
    }
    
    /* Header Styling */
    h1, h2, h3 {
        font-family: 'Orbitron', monospace !important;
        color: #00ff88 !important;
        text-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        letter-spacing: 2px;
    }
    
    h1 {
        font-size: 3rem !important;
        font-weight: 900 !important;
        text-align: center;
        padding: 20px 0;
        background: linear-gradient(90deg, #00ff88, #00d4ff, #ff00ff, #00ff88);
        background-size: 300% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient-shift 4s ease infinite;
    }
    
    @keyframes gradient-shift {
        0% { background-position: 0% center; }
        50% { background-position: 100% center; }
        100% { background-position: 0% center; }
    }
    
    /* Metric Cards */
    [data-testid="stMetricValue"] {
        font-family: 'Orbitron', monospace !important;
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        color: #00ff88 !important;
        text-shadow: 0 0 15px rgba(0, 255, 136, 0.6);
    }
    
    [data-testid="stMetricLabel"] {
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        color: #8892b0 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Metric Container with hover */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, rgba(10, 25, 47, 0.9), rgba(30, 40, 70, 0.7)) !important;
        border: 2px solid rgba(0, 255, 136, 0.3) !important;
        border-radius: 15px !important;
        padding: 20px !important;
        box-shadow: 0 8px 32px rgba(0, 255, 136, 0.2) !important;
        backdrop-filter: blur(10px) !important;
        transition: all 0.4s ease !important;
    }
    
    [data-testid="metric-container"]:hover {
        border-color: rgba(0, 255, 136, 0.8) !important;
        box-shadow: 0 16px 48px rgba(0, 255, 136, 0.5) !important;
        transform: translateY(-8px) scale(1.02) !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a192f 0%, #1a2332 100%) !important;
        border-right: 2px solid rgba(0, 255, 136, 0.3) !important;
    }
    
    /* Buttons with hover */
    .stButton>button {
        background: linear-gradient(135deg, #00ff88, #00d4ff) !important;
        color: #0a192f !important;
        font-family: 'Orbitron', monospace !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 30px !important;
        font-size: 1.1rem !important;
        letter-spacing: 1px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(0, 255, 136, 0.3) !important;
    }
    
    .stButton>button:hover {
        transform: scale(1.08) translateY(-3px) !important;
        box-shadow: 0 8px 30px rgba(0, 255, 136, 0.6) !important;
    }
    
    /* Selectbox */
    [data-baseweb="select"] {
        transition: all 0.3s ease !important;
    }
    
    [data-baseweb="select"]:hover {
        transform: scale(1.02) !important;
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 10px 25px;
        border-radius: 25px;
        font-family: 'Orbitron', monospace;
        font-weight: 700;
        font-size: 1rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin: 5px;
        transition: all 0.3s ease;
        cursor: default;
    }
    
    .status-badge:hover {
        transform: scale(1.15) rotate(3deg);
    }
    
    .critical {
        background: linear-gradient(135deg, #ff0844, #ff4444);
        color: white;
        box-shadow: 0 4px 20px rgba(255, 8, 68, 0.5);
        animation: pulse-critical 2s ease-in-out infinite;
    }
    
    @keyframes pulse-critical {
        0%, 100% { 
            box-shadow: 0 4px 20px rgba(255, 8, 68, 0.5);
        }
        50% { 
            box-shadow: 0 8px 40px rgba(255, 8, 68, 0.9);
        }
    }
    
    .high {
        background: linear-gradient(135deg, #ff6b35, #f7931e);
        color: white;
        box-shadow: 0 4px 20px rgba(255, 107, 53, 0.5);
    }
    
    .high:hover {
        box-shadow: 0 8px 35px rgba(255, 107, 53, 0.8);
    }
    
    .medium {
        background: linear-gradient(135deg, #ffd700, #ffed4e);
        color: #0a192f;
        box-shadow: 0 4px 20px rgba(255, 215, 0, 0.5);
    }
    
    .medium:hover {
        box-shadow: 0 8px 35px rgba(255, 215, 0, 0.8);
    }
    
    .low {
        background: linear-gradient(135deg, #00d4ff, #0099ff);
        color: white;
        box-shadow: 0 4px 20px rgba(0, 212, 255, 0.5);
    }
    
    .low:hover {
        box-shadow: 0 8px 35px rgba(0, 212, 255, 0.8);
    }
    
    /* Action items with slide */
    .action-item {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.1), rgba(0, 212, 255, 0.1));
        border-left: 4px solid #00ff88;
        padding: 18px 25px;
        margin: 12px 0;
        border-radius: 10px;
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.1rem;
        color: #e6f1ff;
        transition: all 0.4s ease;
    }
    
    .action-item:hover {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.25), rgba(0, 212, 255, 0.25));
        transform: translateX(20px) scale(1.02);
        box-shadow: 0 8px 30px rgba(0, 255, 136, 0.4);
        border-left-width: 8px;
    }
    
    /* Timeline item */
    .timeline-item {
        background: rgba(30, 40, 70, 0.5);
        border-left: 3px solid #00d4ff;
        padding: 15px 20px;
        margin: 10px 0;
        border-radius: 8px;
        font-family: 'Rajdhani', sans-serif;
        color: #8892b0;
        transition: all 0.3s ease;
    }
    
    .timeline-item:hover {
        background: rgba(30, 40, 70, 0.9);
        border-left-color: #00ff88;
        border-left-width: 6px;
        transform: translateX(15px);
        box-shadow: 0 6px 25px rgba(0, 212, 255, 0.4);
    }
    
    /* Card container with lift */
    .card {
        background: linear-gradient(135deg, rgba(10, 25, 47, 0.95), rgba(30, 40, 70, 0.9));
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        transition: all 0.4s ease;
    }
    
    .card:hover {
        border-color: rgba(0, 255, 136, 0.7);
        box-shadow: 0 20px 60px rgba(0, 255, 136, 0.3);
        transform: translateY(-10px) scale(1.01);
    }
    
    /* Divider with animation */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #00ff88, #00d4ff, #00ff88, transparent);
        background-size: 200% 100%;
        margin: 30px 0;
        animation: shimmer 3s linear infinite;
    }
    
    @keyframes shimmer {
        0% { background-position: -100% 0; }
        100% { background-position: 100% 0; }
    }
    
    /* Tabs hover */
    button[data-baseweb="tab"] {
        transition: all 0.3s ease !important;
    }
    
    button[data-baseweb="tab"]:hover {
        transform: translateY(-3px) !important;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 12px;
        height: 12px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0a192f;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00ff88, #00d4ff);
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #00d4ff, #ff00ff);
        box-shadow: 0 0 10px rgba(0, 255, 136, 0.5);
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    with open("output/incident_report.json") as f:
        incident_reports = json.load(f)
    with open("output/executive_report.json") as f:
        executive_reports = json.load(f)
    return incident_reports, executive_reports

try:
    incident_reports, executive_reports = load_data()
except FileNotFoundError:
    st.error("⚠️ Data files not found. Please run `python main.py` first to generate reports.")
    st.stop()

# Header with animated title
st.markdown("""
    <h1>🛡️ SOC COMMAND CENTER</h1>
    <p style='text-align: center; font-size: 1.2rem; color: #00d4ff; font-family: Rajdhani, sans-serif; margin-top: -15px;'>
        Real-Time Incident Response & Threat Intelligence Dashboard
    </p>
""", unsafe_allow_html=True)

st.markdown("---")

# Sidebar with enhanced styling
with st.sidebar:
    st.markdown("### 🎯 INCIDENT SELECTOR")
    
    # Get incident IDs
    incident_ids = [i["incident_id"] for i in incident_reports]
    
    selected_incident = st.selectbox(
        "Choose Incident",
        incident_ids,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 GLOBAL STATS")
    total_incidents = len(incident_reports)
    critical_count = sum(1 for i in incident_reports if i["severity"] == "CRITICAL")
    high_count = sum(1 for i in incident_reports if i["severity"] == "HIGH")
    
    st.metric("Total Incidents", total_incidents)
    st.metric("Critical", critical_count)
    st.metric("High Priority", high_count)
    
    st.markdown("---")
    
    # Severity Distribution Pie Chart
    st.markdown("### 🎯 SEVERITY BREAKDOWN")
    severity_counts = {}
    for i in incident_reports:
        sev = i["severity"]
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
    
    colors_map = {
        'CRITICAL': '#ff0844',
        'HIGH': '#ff6b35',
        'MEDIUM': '#ffd700',
        'LOW': '#00d4ff'
    }
    
    fig_pie = go.Figure(data=[go.Pie(
        labels=list(severity_counts.keys()),
        values=list(severity_counts.values()),
        hole=0.5,
        marker=dict(colors=[colors_map.get(k, '#00ff88') for k in severity_counts.keys()]),
        textfont=dict(size=14, family="Orbitron, monospace", color="white")
    )])
    
    fig_pie.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=True,
        legend=dict(
            font=dict(color="#8892b0", size=10, family="Rajdhani, sans-serif"),
            bgcolor="rgba(10, 25, 47, 0.8)"
        ),
        margin=dict(t=0, b=0, l=0, r=0),
        height=250
    )
    
    st.plotly_chart(fig_pie, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### ℹ️ ABOUT")
    st.markdown("""
    <p style='font-size: 0.9rem; color: #64748b;'>
    This dashboard provides real-time visibility into security incidents,
    automated response playbooks, and executive-level reporting.
    </p>
    """, unsafe_allow_html=True)

# Get selected incident data
incident = next(i for i in incident_reports if i["incident_id"] == selected_incident)
executive = next(e for e in executive_reports if e["Incident ID"] == selected_incident)

# Top metrics with enhanced styling
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🆔 INCIDENT ID", incident["incident_id"])

with col2:
    severity = incident["severity"]
    severity_class = severity.lower()
    st.markdown(f"""
        <div style='text-align: center;'>
            <p style='color: #8892b0; font-size: 1.1rem; margin-bottom: 10px; text-transform: uppercase; letter-spacing: 1px;'>⚠️ SEVERITY</p>
            <span class='status-badge {severity_class}'>{severity}</span>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.metric("🎯 INCIDENT TYPE", incident["alert_type"])

with col4:
    status = executive["Status"]
    st.metric("📊 STATUS", status)

st.markdown("---")

# Main content area with tabs
tab1, tab2, tab3, tab4 = st.tabs(["📋 OVERVIEW", "🔧 RESPONSE ACTIONS", "⏱️ TIMELINE", "📄 EXECUTIVE REPORT"])

with tab1:
    # Overview Section
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### 📘 RESPONSE PLAYBOOK")
        st.markdown(f"""
            <div class='card'>
                <p style='font-size: 1.2rem; color: #00ff88; font-weight: 600;'>{incident["playbook"]}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🎯 INCIDENT DETAILS")
        
        # Create a more visual details section
        details_col1, details_col2 = st.columns(2)
        
        with details_col1:
            st.markdown(f"""
                <div class='card'>
                    <p><strong>🔐 User:</strong> {incident.get('user', 'N/A')}</p>
                    <p><strong>📡 Source IP:</strong> {incident.get('source_ip', 'N/A')}</p>
                    <p><strong>⚡ Risk Score:</strong> {incident.get('risk_score', 'N/A')}</p>
                </div>
            """, unsafe_allow_html=True)
        
        with details_col2:
            st.markdown(f"""
                <div class='card'>
                    <p><strong>🆔 Incident ID:</strong> {incident['incident_id']}</p>
                    <p><strong>🏷️ Alert Type:</strong> {incident['alert_type']}</p>
                    <p><strong>📊 Severity:</strong> {incident['severity']}</p>
                </div>
            """, unsafe_allow_html=True)
    
    with col_right:
        # Risk Score Gauge
        st.markdown("### 📊 RISK SCORE")
        risk_score = incident.get('risk_score', 50)
        
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Risk Level", 'font': {'color': '#8892b0', 'family': 'Rajdhani, sans-serif'}},
            number={'font': {'color': '#00ff88', 'family': 'Orbitron, monospace', 'size': 40}},
            gauge={
                'axis': {'range': [None, 100], 'tickcolor': "#8892b0"},
                'bar': {'color': "#00ff88"},
                'bgcolor': "rgba(30, 40, 70, 0.3)",
                'borderwidth': 2,
                'bordercolor': "rgba(0, 255, 136, 0.3)",
                'steps': [
                    {'range': [0, 40], 'color': 'rgba(0, 212, 255, 0.3)'},
                    {'range': [40, 60], 'color': 'rgba(255, 215, 0, 0.3)'},
                    {'range': [60, 80], 'color': 'rgba(255, 107, 53, 0.3)'},
                    {'range': [80, 100], 'color': 'rgba(255, 8, 68, 0.3)'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 80
                }
            }
        ))
        
        fig_gauge.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font={'color': "#8892b0", 'family': "Rajdhani, sans-serif"},
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        
        st.plotly_chart(fig_gauge, use_container_width=True)

with tab2:
    # Response Actions
    st.markdown("### ✅ EXECUTED RESPONSE ACTIONS")
    
    for idx, action in enumerate(incident["executed_actions"], 1):
        st.markdown(f"""
            <div class='action-item'>
                <strong>Step {idx}:</strong> {action}
            </div>
        """, unsafe_allow_html=True)
    
    # Action visualization
    if len(incident["executed_actions"]) > 0:
        st.markdown("### 📈 RESPONSE PROGRESS")
        
        action_df = pd.DataFrame({
            'Action': [f"Step {i+1}" for i in range(len(incident["executed_actions"]))],
            'Status': ['Completed'] * len(incident["executed_actions"]),
            'Progress': [100] * len(incident["executed_actions"])
        })
        
        fig_bar = px.bar(
            action_df,
            x='Progress',
            y='Action',
            orientation='h',
            text='Status',
            color='Progress',
            color_continuous_scale=['#00d4ff', '#00ff88'],
        )
        
        fig_bar.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#8892b0', family='Rajdhani, sans-serif'),
            xaxis=dict(showgrid=False, range=[0, 100]),
            yaxis=dict(showgrid=False),
            showlegend=False,
            height=300,
            margin=dict(l=0, r=0, t=20, b=20)
        )
        
        fig_bar.update_traces(textfont_color='white', textposition='inside')
        
        st.plotly_chart(fig_bar, use_container_width=True)

with tab3:
    # Timeline Section
    st.markdown("### ⏱️ INCIDENT TIMELINE")
    
    if "timeline" in incident and incident["timeline"]:
        timeline_df = pd.DataFrame(incident["timeline"])
        
        # Display as styled cards
        for _, row in timeline_df.iterrows():
            st.markdown(f"""
                <div class='timeline-item'>
                    <strong>⏰ {row.get('timestamp', 'N/A')}</strong><br>
                    {row.get('event', 'No description')}
                </div>
            """, unsafe_allow_html=True)
        
        # Timeline visualization
        st.markdown("### 📊 VISUAL TIMELINE")
        
        fig_timeline = go.Figure()
        
        for idx, row in timeline_df.iterrows():
            fig_timeline.add_trace(go.Scatter(
                x=[idx],
                y=[1],
                mode='markers+text',
                marker=dict(size=20, color='#00ff88', line=dict(color='#00d4ff', width=2)),
                text=[row.get('event', '')[:30] + '...'],
                textposition="top center",
                textfont=dict(color='#8892b0', family='Rajdhani, sans-serif', size=10),
                showlegend=False
            ))
        
        fig_timeline.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 2]),
            height=200,
            margin=dict(l=0, r=0, t=50, b=0)
        )
        
        st.plotly_chart(fig_timeline, use_container_width=True)
    else:
        st.info("No timeline data available for this incident.")

with tab4:
    # Executive Summary
    st.markdown("### 📄 EXECUTIVE SUMMARY")
    
    st.markdown(f"""
        <div class='card'>
            <p style='font-size: 1.15rem; line-height: 1.8; color: #e6f1ff;'>
                {executive["Summary"]}
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🔍 FOLLOW-UP RECOMMENDATIONS")
    
    for idx, rec in enumerate(executive["Follow-Up Recommendations"], 1):
        st.markdown(f"""
            <div class='action-item' style='border-left-color: #ffd700;'>
                <strong>Recommendation {idx}:</strong> {rec}
            </div>
        """, unsafe_allow_html=True)
    
    # Download button
    st.markdown("### 📥 EXPORT REPORT")
    
    report_data = {
        "incident": incident,
        "executive_summary": executive
    }
    
    report_json = json.dumps(report_data, indent=2)
    
    st.download_button(
        label="⬇️ Download Full Report (JSON)",
        data=report_json,
        file_name=f"incident_report_{selected_incident}.json",
        mime="application/json"
    )

# Footer
st.markdown("---")
st.markdown("""
    <p style='text-align: center; color: #64748b; font-size: 0.9rem; font-family: Rajdhani, sans-serif;'>
        🛡️ SOC Incident Response & Playbook Engine | Powered by Advanced Threat Intelligence
    </p>
""", unsafe_allow_html=True)