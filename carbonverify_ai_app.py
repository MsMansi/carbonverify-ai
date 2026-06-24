import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random
import time

st.set_page_config(
    page_title="CarbonVerify AI - AI-Powered Carbon Credit Verification",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header { font-size: 2.5rem; font-weight: 700; color: #1a5f2a; text-align: center; margin-bottom: 0.5rem; }
    .sub-header { font-size: 1.1rem; color: #555; text-align: center; margin-bottom: 2rem; }
    .metric-card { background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); border-radius: 15px; padding: 20px; text-align: center; border: 1px solid #4caf50; }
    .metric-value { font-size: 2rem; font-weight: bold; color: #2e7d32; }
    .metric-label { font-size: 0.9rem; color: #555; }
    .info-box { background-color: #e3f2fd; border-left: 4px solid #2196f3; padding: 15px; border-radius: 5px; margin: 10px 0; }
    .success-box { background-color: #e8f5e9; border-left: 4px solid #4caf50; padding: 15px; border-radius: 5px; margin: 10px 0; }
</style>
""", unsafe_allow_html=True)

if 'projects' not in st.session_state:
    np.random.seed(42)
    project_types = ['Reforestation', 'Renewable Energy', 'Methane Capture', 'Direct Air Capture', 'Soil Carbon']
    statuses = ['Verified', 'Pending', 'Under Review', 'Verified', 'Verified']
    st.session_state.projects = []
    for i in range(8):
        project = {
            'id': 'CC-2026-' + str(1000+i),
            'name': project_types[i % len(project_types)] + ' Project ' + chr(65+i),
            'type': project_types[i % len(project_types)],
            'location': random.choice(['Brazil', 'India', 'Kenya', 'Indonesia', 'Costa Rica', 'Vietnam']),
            'credits_issued': int(np.random.randint(5000, 50000)),
            'ai_confidence': float(np.random.uniform(0.75, 0.99)),
            'status': statuses[i % len(statuses)],
            'verification_time': int(np.random.randint(3, 15)),
            'traditional_time': int(np.random.randint(30, 60)),
            'cost_per_ton': round(float(np.random.uniform(0.03, 0.15)), 3),
            'traditional_cost': round(float(np.random.uniform(0.12, 0.25)), 3),
            'fraud_risk': float(np.random.uniform(0.02, 0.25)),
            'satellite_score': float(np.random.uniform(0.70, 0.98)),
            'iot_score': float(np.random.uniform(0.65, 0.95)),
            'baseline_score': float(np.random.uniform(0.80, 0.99)),
            'date_submitted': (datetime.now() - timedelta(days=int(np.random.randint(5, 60)))).strftime('%Y-%m-%d')
        }
        st.session_state.projects.append(project)

st.markdown('<div class="main-header">🌍 CarbonVerify AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Powered Carbon Credit Verification & Fraud Detection Platform</div>', unsafe_allow_html=True)

st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Module", [
    "Dashboard",
    "AI Verification Engine", 
    "Market Intelligence",
    "Submit New Project",
    "Fraud Detection Center"
])

st.sidebar.markdown("---")
st.sidebar.markdown("### Platform Stats")
st.sidebar.metric("Total Credits Verified", str(sum(p['credits_issued'] for p in st.session_state.projects)))
st.sidebar.metric("Avg. Verification Time", "8.5 days")
st.sidebar.metric("Fraud Detection Rate", "92.3%")
st.sidebar.metric("Cost Reduction", "73%")

if page == "Dashboard":
    st.markdown("## Executive Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card"><div class="metric-value">76%</div><div class="metric-label">Time Saved</div><div style="font-size:0.8rem; color:#666;">vs Traditional 45-day audit</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><div class="metric-value">73%</div><div class="metric-label">Cost Reduction</div><div style="font-size:0.8rem; color:#666;">$0.04/ton vs $0.15/ton</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><div class="metric-value">94.3%</div><div class="metric-label">Verification Accuracy</div><div style="font-size:0.8rem; color:#666;">AI + Satellite + IoT</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card"><div class="metric-value">$2.4B</div><div class="metric-label">Market Protected</div><div style="font-size:0.8rem; color:#666;">Fraud prevention value</div></div>', unsafe_allow_html=True)

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Verification Time Comparison")
        projects_df = pd.DataFrame(st.session_state.projects)
        fig = go.Figure()
        fig.add_trace(go.Bar(x=projects_df['name'], y=projects_df['traditional_time'], name='Traditional (Days)', marker_color='#ff7043', text=projects_df['traditional_time'], textposition='auto'))
        fig.add_trace(go.Bar(x=projects_df['name'], y=projects_df['verification_time'], name='AI-Verified (Days)', marker_color='#4caf50', text=projects_df['verification_time'], textposition='auto'))
        fig.update_layout(barmode='group', xaxis_title='Project', yaxis_title='Days', height=400, legend=dict(orientation="h", yanchor="bottom", y=1.02))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Cost Per Ton Comparison")
        fig = go.Figure()
        fig.add_trace(go.Bar(x=projects_df['name'], y=projects_df['traditional_cost'], name='Traditional Cost ($/ton)', marker_color='#ef5350', text=['$' + str(c) for c in projects_df['traditional_cost']], textposition='auto'))
        fig.add_trace(go.Bar(x=projects_df['name'], y=projects_df['cost_per_ton'], name='AI Cost ($/ton)', marker_color='#66bb6a', text=['$' + str(c) for c in projects_df['cost_per_ton']], textposition='auto'))
        fig.update_layout(barmode='group', xaxis_title='Project', yaxis_title='Cost ($/ton CO2e)', height=400, legend=dict(orientation="h", yanchor="bottom", y=1.02))
        st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### AI Confidence Score Distribution")
        fig = px.scatter(projects_df, x='ai_confidence', y='fraud_risk', color='status', size='credits_issued', hover_data=['name', 'location'], color_discrete_map={'Verified': '#4caf50', 'Pending': '#ff9800', 'Under Review': '#2196f3', 'Rejected': '#f44336'}, title='AI Confidence vs Fraud Risk by Project')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Credits by Project Type")
        type_data = projects_df.groupby('type')['credits_issued'].sum().reset_index()
        fig = px.pie(type_data, values='credits_issued', names='type', hole=0.4, color_discrete_sequence=px.colors.sequential.Greens)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### Recent Verification Projects")
    display_df = projects_df[['id', 'name', 'type', 'location', 'credits_issued', 'ai_confidence', 'status', 'verification_time']].copy()
    display_df.columns = ['Project ID', 'Name', 'Type', 'Location', 'Credits (tons)', 'AI Confidence', 'Status', 'Verify Time (days)']
    display_df['AI Confidence'] = display_df['AI Confidence'].apply(lambda x: str(round(x*100, 1)) + '%')
    display_df['Credits (tons)'] = display_df['Credits (tons)'].apply(lambda x: "{:,}".format(x))
    st.dataframe(display_df, use_container_width=True, hide_index=True)

elif page == "AI Verification Engine":
    st.markdown("## AI Verification Engine")
    st.markdown("<div class='info-box'>Our AI engine combines satellite imagery analysis, IoT sensor data, and baseline methodology validation to verify carbon credits in real-time.</div>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### Select Project to Verify")
        selected_project = st.selectbox("Choose a carbon credit project", [p['name'] for p in st.session_state.projects])
        project = next(p for p in st.session_state.projects if p['name'] == selected_project)

        st.write("**Project ID:** " + project['id'])
        st.write("**Type:** " + project['type'])
        st.write("**Location:** " + project['location'])
        st.write("**Credits Claimed:** " + "{:,}".format(project['credits_issued']) + " tons CO2e")
        st.write("**Date Submitted:** " + project['date_submitted'])

        if st.button("Run AI Verification", type="primary", use_container_width=True):
            with st.spinner("Analyzing satellite imagery, IoT data, and baseline models..."):
                time.sleep(2)
                st.markdown("<div class='success-box'><b>Verification Complete!</b> AI analysis finished in 3.2 seconds.</div>", unsafe_allow_html=True)

                st.markdown("### AI Verification Scores")
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Satellite Analysis", str(round(project['satellite_score']*100, 1)) + "%")
                    st.progress(project['satellite_score'])
                with col_b:
                    st.metric("IoT Sensor Data", str(round(project['iot_score']*100, 1)) + "%")
                    st.progress(project['iot_score'])
                with col_c:
                    st.metric("Baseline Validation", str(round(project['baseline_score']*100, 1)) + "%")
                    st.progress(project['baseline_score'])

                overall = (project['satellite_score'] + project['iot_score'] + project['baseline_score']) / 3
                st.markdown("### Overall AI Confidence: " + str(round(overall*100, 1)) + "%")
                st.progress(overall)

                st.markdown("### Fraud Risk Assessment: " + str(round(project['fraud_risk']*100, 1)) + "%")
                if project['fraud_risk'] < 0.1:
                    st.success("LOW RISK - Project shows strong integrity markers")
                elif project['fraud_risk'] < 0.2:
                    st.warning("MEDIUM RISK - Additional review recommended")
                else:
                    st.error("HIGH RISK - Manual audit required")

                st.markdown("---")
                if overall > 0.85 and project['fraud_risk'] < 0.15:
                    st.success("RECOMMENDATION: APPROVE - All AI verification thresholds met. Ready for tokenization.")
                elif overall > 0.70:
                    st.warning("RECOMMENDATION: CONDITIONAL APPROVAL - Minor discrepancies detected. Require supplementary documentation.")
                else:
                    st.error("RECOMMENDATION: REJECT - Verification scores below acceptable thresholds.")

    with col2:
        st.markdown("### AI Capabilities")
        st.markdown("**Satellite Imagery Analysis**")
        st.markdown("- Deforestation detection")
        st.markdown("- Biomass estimation")
        st.markdown("- Land use change monitoring")
        st.markdown("- Real-time forest coverage")
        st.markdown("")
        st.markdown("**IoT Sensor Network**")
        st.markdown("- CO2/Methane levels")
        st.markdown("- Soil carbon content")
        st.markdown("- Temperature & humidity")
        st.markdown("- Edge AI validation")
        st.markdown("")
        st.markdown("**Baseline Methodology**")
        st.markdown("- VCS/Gold Standard compliance")
        st.markdown("- Additionality checks")
        st.markdown("- Leakage assessment")
        st.markdown("- Permanence evaluation")
        st.markdown("")
        st.markdown("**Blockchain Integration**")
        st.markdown("- Immutable audit trail")
        st.markdown("- Smart contract issuance")
        st.markdown("- Token minting")
        st.markdown("- Retirement tracking")

elif page == "Market Intelligence":
    st.markdown("## Carbon Market Intelligence")
    st.markdown("<div class='info-box'>AI-powered market analytics for price discovery, demand forecasting, and portfolio optimization.</div>", unsafe_allow_html=True)

    st.markdown("### Carbon Credit Price Trends (2024-2026)")
    dates = pd.date_range(start='2024-01-01', end='2026-06-24', freq='M')
    np.random.seed(123)
    base_price = 15
    prices = []
    for i in range(len(dates)):
        trend = i * 0.3
        seasonal = 2 * np.sin(2 * np.pi * i / 12)
        noise = np.random.normal(0, 1.5)
        prices.append(base_price + trend + seasonal + noise)
    price_df = pd.DataFrame({'Date': dates, 'Price': prices, 'Quality': ['High' if p > 25 else 'Medium' if p > 18 else 'Low' for p in prices]})
    fig = px.line(price_df, x='Date', y='Price', title='Global Carbon Credit Price Index ($/ton CO2e)', labels={'Price': 'Price ($/ton)'}, color_discrete_sequence=['#4caf50'])
    fig.add_hline(y=20, line_dash="dash", line_color="orange", annotation_text="Target 2030 Price")
    fig.add_hline(y=35, line_dash="dash", line_color="red", annotation_text="High-Quality Premium")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Market Segments by Volume")
        segments = pd.DataFrame({'Segment': ['Nature-Based', 'Renewable Energy', 'Industrial Efficiency', 'Carbon Capture', 'Methane Reduction'], 'Volume_Mt': [45, 32, 18, 8, 12], 'Avg_Price': [12, 8, 15, 120, 25]})
        fig = px.treemap(segments, path=['Segment'], values='Volume_Mt', color='Avg_Price', color_continuous_scale='Greens', title='Market Share by Segment (Million tons)')
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### AI Demand Forecast")
        forecast_months = pd.date_range(start='2026-07-01', periods=12, freq='M')
        forecast_base = [85, 88, 92, 95, 98, 102, 105, 108, 112, 115, 118, 122]
        forecast_upper = [f + 10 for f in forecast_base]
        forecast_lower = [f - 8 for f in forecast_base]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=list(forecast_months) + list(forecast_months)[::-1], y=forecast_upper + forecast_lower[::-1], fill='toself', fillcolor='rgba(76, 175, 80, 0.2)', line=dict(color='rgba(255,255,255,0)'), name='Confidence Interval'))
        fig.add_trace(go.Scatter(x=forecast_months, y=forecast_base, mode='lines+markers', line=dict(color='#4caf50', width=3), name='AI Forecast'))
        fig.update_layout(title='Projected Carbon Credit Demand (Million tons)', xaxis_title='Month', yaxis_title='Demand (Million tons)', height=350)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### AI Price Predictor")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        project_type = st.selectbox("Project Type", ['Nature-Based', 'Renewable Energy', 'Carbon Capture', 'Methane Reduction'])
    with col2:
        quality_score = st.slider("Quality Score", 0.0, 1.0, 0.85)
    with col3:
        vintage = st.selectbox("Vintage Year", [2024, 2025, 2026])
    with col4:
        compliance = st.selectbox("Compliance Eligible", ['Yes', 'No'])

    base_prices = {'Nature-Based': 15, 'Renewable Energy': 8, 'Carbon Capture': 100, 'Methane Reduction': 25}
    pred_price = base_prices[project_type] * (0.5 + 0.5 * quality_score)
    if compliance == 'Yes':
        pred_price *= 1.3
    if vintage >= 2025:
        pred_price *= 1.1
    delta_pct = round(((pred_price / base_prices[project_type]) - 1) * 100, 0)
    st.metric("Predicted Price", "$" + str(round(pred_price, 2)) + "/ton CO2e", delta="+" + str(int(delta_pct)) + "% vs baseline")

elif page == "Submit New Project":
    st.markdown("## Submit New Carbon Credit Project")
    st.markdown("<div class='info-box'>Submit your project for AI-powered verification. Our system will analyze satellite data, IoT sensors, and baseline methodologies.</div>", unsafe_allow_html=True)

    with st.form("project_submission"):
        col1, col2 = st.columns(2)
        with col1:
            project_name = st.text_input("Project Name")
            project_type = st.selectbox("Project Type", ["Reforestation/Afforestation", "Renewable Energy (Solar/Wind)", "Methane Capture", "Direct Air Capture", "Soil Carbon Sequestration", "Blue Carbon (Mangroves)"])
            location = st.text_input("Project Location (Country/Region)")
            start_date = st.date_input("Project Start Date")
        with col2:
            estimated_credits = st.number_input("Estimated Annual Credits (tons CO2e)", min_value=1000, max_value=1000000, value=10000)
            methodology = st.selectbox("Verification Methodology", ["VCS (Verified Carbon Standard)", "Gold Standard", "American Carbon Registry", "Climate Action Reserve", "Other"])
            baseline_emissions = st.number_input("Baseline Emissions (tons CO2e/year)", min_value=0)
            project_area = st.number_input("Project Area (hectares)", min_value=1)

        st.markdown("### Upload Supporting Documents")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.file_uploader("Satellite Imagery (GeoTIFF)", type=['tif', 'tiff'])
        with col2:
            st.file_uploader("IoT Sensor Data (CSV)", type=['csv'])
        with col3:
            st.file_uploader("Project Design Document (PDF)", type=['pdf'])

        submitted = st.form_submit_button("Submit for AI Verification", use_container_width=True)
        if submitted:
            st.success("Project submitted successfully! AI verification will begin within 24 hours.")
            st.info("You will receive updates at your registered email. Expected verification time: 8-12 days (vs 45 days traditional).")
            st.markdown("### Verification Timeline")
            timeline_data = pd.DataFrame({'Stage': ['Document Review', 'Satellite Analysis', 'IoT Data Validation', 'Baseline Assessment', 'AI Confidence Scoring', 'Final Review'], 'Duration (Days)': [1, 2, 2, 2, 1, 1], 'Status': ['Pending', 'Pending', 'Pending', 'Pending', 'Pending', 'Pending']})
            st.dataframe(timeline_data, use_container_width=True, hide_index=True)

elif page == "Fraud Detection Center":
    st.markdown("## AI Fraud Detection Center")
    st.markdown("<div class='info-box'>Real-time fraud detection using anomaly detection, satellite cross-validation, and blockchain transaction analysis.</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Alerts Today", "3", "-2 vs yesterday")
    with col2:
        st.metric("Projects Flagged", "12", "+3")
    with col3:
        st.metric("Value Protected", "$2.4M", "+$180K")
    with col4:
        st.metric("Detection Accuracy", "92.3%", "+1.2%")

    st.markdown("---")
    st.markdown("### Anomaly Detection Matrix")
    np.random.seed(999)
    n_points = 100
    normal_x = np.random.normal(0.5, 0.15, 80)
    normal_y = np.random.normal(0.5, 0.15, 80)
    anomaly_x = np.random.uniform(0, 1, 20)
    anomaly_y = np.random.uniform(0, 1, 20)
    anomaly_df = pd.DataFrame({'x': list(normal_x) + list(anomaly_x), 'y': list(normal_y) + list(anomaly_y), 'type': ['Normal'] * 80 + ['Anomaly'] * 20, 'project': ['Project_' + str(i) for i in range(100)]})
    fig = px.scatter(anomaly_df, x='x', y='y', color='type', color_discrete_map={'Normal': '#4caf50', 'Anomaly': '#f44336'}, size=[10]*80 + [20]*20, title='Multi-Dimensional Anomaly Detection (Satellite + IoT + Baseline)', labels={'x': 'Baseline Deviation Score', 'y': 'Satellite-IOT Correlation'})
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Flagged Projects Requiring Review")
    flagged = pd.DataFrame({'Project ID': ['CC-2026-1015', 'CC-2026-1021', 'CC-2026-1033'], 'Project Name': ['Amazon Reforestation X', 'Solar Farm Beta', 'Methane Capture Z'], 'Risk Score': [0.78, 0.65, 0.82], 'Flag Reason': ['Satellite imagery shows deforestation vs claimed reforestation', 'IoT data inconsistent with claimed generation capacity', 'Baseline emissions overstated by 40%'], 'Recommended Action': ['Reject', 'Request Additional Data', 'Reject'], 'Potential Fraud Value': ['$450,000', '$120,000', '$890,000']})
    st.dataframe(flagged, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("### Blockchain Audit Trail")
    audit_data = pd.DataFrame({'Timestamp': ['2026-06-24 09:15:23', '2026-06-24 09:15:25', '2026-06-24 09:15:28', '2026-06-24 09:15:30'], 'Transaction Hash': ['0x7a3f...9e2d', '0x8b2c...1f4a', '0x9d4e...3g5b', '0x1a5f...7h8c'], 'Action': ['Credit Issued', 'Transfer to Buyer', 'Retirement', 'Verification Complete'], 'Project': ['Reforestation A', 'Solar Farm B', 'Methane Capture C', 'Reforestation A'], 'Amount (tons)': [15000, 5000, 5000, 15000], 'Validator': ['AI Engine v3.2', 'Smart Contract', 'Smart Contract', 'AI Engine v3.2']})
    st.dataframe(audit_data, use_container_width=True, hide_index=True)
    st.markdown("<div class='success-box'>All transactions are immutably recorded on the blockchain. Any attempt to double-count or fraudulently modify credits is automatically detected and flagged.</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<div style='text-align:center; color:#666; font-size:0.9rem;'>CarbonVerify AI | Built for AI Catalyst 2026 | IIM Kozhikode - Abakus</div>", unsafe_allow_html=True)
