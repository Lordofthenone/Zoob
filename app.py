"""
Steel AI Agent - Streamlit Application
AI-powered steel ingot production management system
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
from typing import Optional, Dict, Any
import os
from dotenv import load_dotenv

# Import custom modules
from metallurgy import (
    GOST_SPECIFICATIONS,
    optimize_charge,
    calculate_trim_adjustment,
    generate_alerts,
)
from deepseek_agent import DeepseekAgent
from database import SteelAgentDatabase

load_dotenv()

# ============================================================================
# Page Configuration
# ============================================================================

st.set_page_config(
    page_title="Steel AI Agent",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #0f1419;
        color: #ffffff;
    }
    .stTabs [data-baseweb="tab-list"] button {
        background-color: #1e2330;
        color: #ffffff;
    }
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
        background-color: #00d084;
        color: #000000;
    }
    .metric-card {
        background-color: #1e2330;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #00d084;
    }
    .alert-critical {
        background-color: #3d1f1f;
        border-left: 4px solid #ff4444;
    }
    .alert-warning {
        background-color: #3d2f1f;
        border-left: 4px solid #ffaa00;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# Session State Initialization
# ============================================================================

if "db" not in st.session_state:
    st.session_state.db = SteelAgentDatabase()

if "llm_agent" not in st.session_state:
    try:
        st.session_state.llm_agent = DeepseekAgent()
    except ValueError:
        st.session_state.llm_agent = None

if "current_session_id" not in st.session_state:
    st.session_state.current_session_id = None

if "current_session" not in st.session_state:
    st.session_state.current_session = None

# ============================================================================
# Header
# ============================================================================

col1, col2, col3 = st.columns([2, 3, 1])

with col1:
    st.title("⚙️ Steel AI Agent")
    st.caption("AI-Powered Steel Ingot Production Management")

with col3:
    if st.session_state.llm_agent:
        st.success("🤖 Deepseek LLM Connected")
    else:
        st.warning("⚠️ LLM Not Available")

# ============================================================================
# Sidebar Navigation
# ============================================================================

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "New Session",
        "Session Analysis",
        "Charge Optimization",
        "Furnace Control",
        "History & Reports",
        "Settings",
    ],
)

# Session selector
st.sidebar.markdown("---")
st.sidebar.subheader("Current Session")
sessions = st.session_state.db.get_all_sessions(limit=10)
session_options = {
    f"{s['grade']} - {s['target_tonnage']}T ({s['status']})": s["id"]
    for s in sessions
}

if session_options:
    selected_session = st.sidebar.selectbox(
        "Select Session",
        list(session_options.keys()),
        index=0,
    )
    st.session_state.current_session_id = session_options[selected_session]
    st.session_state.current_session = st.session_state.db.get_session(
        st.session_state.current_session_id
    )

# ============================================================================
# Page: Dashboard
# ============================================================================

if page == "Dashboard":
    st.header("Dashboard")

    if st.session_state.current_session:
        session = st.session_state.current_session
        
        # Metrics Row
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Grade", session["grade"])

        with col2:
            st.metric("Target Tonnage", f"{session['target_tonnage']}T")

        with col3:
            status_color = "🟢" if session["status"] == "melting" else "🔵"
            st.metric("Status", f"{status_color} {session['status'].upper()}")

        with col4:
            created_at = datetime.fromisoformat(session["created_at"])
            duration = datetime.now() - created_at
            st.metric("Duration", f"{duration.seconds // 60} min")

        st.markdown("---")

        # Latest Analysis
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Latest Chemical Analysis")
            latest_analysis = st.session_state.db.get_latest_analysis(
                st.session_state.current_session_id
            )

            if latest_analysis:
                analysis_data = {
                    "Element": ["Carbon", "Manganese", "Silicon", "Phosphorus", "Sulfur"],
                    "Current": [
                        latest_analysis.get("carbon", 0),
                        latest_analysis.get("manganese", 0),
                        latest_analysis.get("silicon", 0),
                        latest_analysis.get("phosphorus", 0),
                        latest_analysis.get("sulfur", 0),
                    ],
                }

                spec = GOST_SPECIFICATIONS[session["grade"]]
                analysis_data["Target"] = [
                    spec["carbon"]["target"],
                    spec["manganese"]["target"],
                    spec["silicon"]["target"],
                    0.025,  # Average for P
                    0.025,  # Average for S
                ]

                df = pd.DataFrame(analysis_data)
                st.dataframe(df, use_container_width=True)

                # Analysis Time
                analysis_time = datetime.fromisoformat(latest_analysis["analysis_time"])
                st.caption(f"Analyzed at: {analysis_time.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                st.info("No chemical analysis recorded yet")

        with col2:
            st.subheader("Latest Furnace Parameters")
            latest_furnace = st.session_state.db.get_latest_furnace_parameters(
                st.session_state.current_session_id
            )

            if latest_furnace:
                furnace_data = {
                    "Parameter": ["Temperature", "Frequency", "Power"],
                    "Value": [
                        f"{latest_furnace.get('temperature', 0):.0f}°C",
                        f"{latest_furnace.get('frequency', 0):.0f} Hz",
                        f"{latest_furnace.get('power_percentage', 0):.0f}%",
                    ],
                }

                df_furnace = pd.DataFrame(furnace_data)
                st.dataframe(df_furnace, use_container_width=True)

                # Furnace Time
                furnace_time = datetime.fromisoformat(latest_furnace["recorded_at"])
                st.caption(f"Recorded at: {furnace_time.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                st.info("No furnace parameters recorded yet")

        st.markdown("---")

        # Alerts Section
        st.subheader("Active Alerts")
        alerts = st.session_state.db.get_unacknowledged_alerts(
            st.session_state.current_session_id
        )

        if alerts:
            for alert in alerts:
                severity_emoji = "🔴" if alert["severity"] == "critical" else "🟠"
                with st.container():
                    col1, col2 = st.columns([4, 1])
                    with col1:
                        st.markdown(
                            f"{severity_emoji} **{alert['alert_type'].upper()}**\n\n{alert['message']}"
                        )
                    with col2:
                        if st.button("Acknowledge", key=f"alert_{alert['id']}"):
                            st.session_state.db.acknowledge_alert(alert["id"])
                            st.rerun()
        else:
            st.success("✅ No active alerts")

    else:
        st.info("Please select a session from the sidebar")

# ============================================================================
# Page: New Session
# ============================================================================

elif page == "New Session":
    st.header("Create New Melting Session")

    col1, col2 = st.columns(2)

    with col1:
        grade = st.selectbox("Steel Grade", ["3SP", "5SP"])
        target_tonnage = st.number_input(
            "Target Tonnage",
            min_value=1,
            max_value=500,
            value=200,
            step=10,
        )

    with col2:
        st.markdown("### GOST 380-2005 Specifications")
        spec = GOST_SPECIFICATIONS[grade]
        st.markdown(f"""
        **Carbon:** {spec['carbon']['min']}-{spec['carbon']['max']}%
        **Manganese:** {spec['manganese']['min']}-{spec['manganese']['max']}%
        **Silicon:** {spec['silicon']['min']}-{spec['silicon']['max']}%
        **Phosphorus:** Max {spec['phosphorus']['max']}%
        **Sulfur:** Max {spec['sulfur']['max']}%
        """)

    notes = st.text_area("Session Notes (Optional)", height=100)

    if st.button("Create Session", type="primary"):
        session_id = st.session_state.db.create_session(grade, target_tonnage, notes)
        st.success(f"✅ Session created! ID: {session_id}")
        st.session_state.current_session_id = session_id
        st.session_state.current_session = st.session_state.db.get_session(session_id)
        st.rerun()

# ============================================================================
# Page: Session Analysis
# ============================================================================

elif page == "Session Analysis":
    st.header("Chemical Analysis & AI Recommendations")

    if st.session_state.current_session:
        session = st.session_state.current_session

        # Input Analysis Data
        st.subheader("Record Chemical Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:
            carbon = st.number_input("Carbon (C) %", min_value=0.0, max_value=5.0, step=0.01)
            manganese = st.number_input("Manganese (Mn) %", min_value=0.0, max_value=5.0, step=0.01)

        with col2:
            silicon = st.number_input("Silicon (Si) %", min_value=0.0, max_value=5.0, step=0.01)
            phosphorus = st.number_input("Phosphorus (P) %", min_value=0.0, max_value=0.1, step=0.001)

        with col3:
            sulfur = st.number_input("Sulfur (S) %", min_value=0.0, max_value=0.1, step=0.001)
            analysis_method = st.selectbox("Analysis Method", ["spectrometer", "manual", "other"])

        if st.button("Record Analysis", type="primary"):
            analysis_id = st.session_state.db.record_analysis(
                st.session_state.current_session_id,
                carbon=carbon,
                manganese=manganese,
                silicon=silicon,
                phosphorus=phosphorus,
                sulfur=sulfur,
                analysis_method=analysis_method,
            )
            st.success(f"✅ Analysis recorded! ID: {analysis_id}")

        st.markdown("---")

        # AI Analysis
        st.subheader("AI-Powered Analysis & Recommendations")

        latest_analysis = st.session_state.db.get_latest_analysis(
            st.session_state.current_session_id
        )

        if latest_analysis and st.session_state.llm_agent:
            if st.button("Get AI Recommendations", type="primary"):
                with st.spinner("Analyzing with Deepseek AI..."):
                    try:
                        # Get furnace parameters
                        latest_furnace = st.session_state.db.get_latest_furnace_parameters(
                            st.session_state.current_session_id
                        )

                        furnace_temp = latest_furnace.get("temperature", 1600) if latest_furnace else 1600
                        furnace_freq = latest_furnace.get("frequency", 950) if latest_furnace else 950
                        furnace_power = latest_furnace.get("power_percentage", 75) if latest_furnace else 75

                        # Call LLM
                        llm_response = st.session_state.llm_agent.analyze_melting_session(
                            grade=session["grade"],
                            target_tonnage=session["target_tonnage"],
                            current_analysis={
                                "carbon": latest_analysis.get("carbon"),
                                "manganese": latest_analysis.get("manganese"),
                                "silicon": latest_analysis.get("silicon"),
                                "phosphorus": latest_analysis.get("phosphorus"),
                                "sulfur": latest_analysis.get("sulfur"),
                            },
                            furnace_temperature=furnace_temp,
                            furnace_frequency=furnace_freq,
                            furnace_power=furnace_power,
                        )

                        # Record interaction
                        st.session_state.db.record_llm_interaction(
                            st.session_state.current_session_id,
                            "analysis",
                            "Analyze melting session",
                            json.dumps(llm_response.raw_response),
                            llm_response.confidence,
                        )

                        # Display results
                        st.success("✅ Analysis Complete")

                        col1, col2 = st.columns([2, 1])

                        with col1:
                            st.markdown("### AI Analysis")
                            st.markdown(llm_response.reasoning)

                        with col2:
                            st.metric("Confidence", f"{llm_response.confidence:.0f}%")

                        st.markdown("### Recommendations")
                        for i, rec in enumerate(llm_response.recommendations, 1):
                            st.markdown(f"{i}. {rec}")

                    except Exception as e:
                        st.error(f"Error: {str(e)}")

        elif not latest_analysis:
            st.info("Record a chemical analysis first")
        elif not st.session_state.llm_agent:
            st.warning("Deepseek LLM not configured. Check your API key.")

        # Analysis History
        st.markdown("---")
        st.subheader("Analysis History")

        history = st.session_state.db.get_analysis_history(
            st.session_state.current_session_id
        )

        if history:
            history_data = []
            for h in history:
                history_data.append({
                    "Time": h["analysis_time"],
                    "C": h.get("carbon", 0),
                    "Mn": h.get("manganese", 0),
                    "Si": h.get("silicon", 0),
                    "P": h.get("phosphorus", 0),
                    "S": h.get("sulfur", 0),
                })

            df_history = pd.DataFrame(history_data)
            st.dataframe(df_history, use_container_width=True)

            # Plot trend
            if len(history) > 1:
                fig = go.Figure()

                for element in ["carbon", "manganese", "silicon"]:
                    values = [h.get(element, 0) for h in reversed(history)]
                    fig.add_trace(
                        go.Scatter(
                            y=values,
                            mode="lines+markers",
                            name=element.upper(),
                        )
                    )

                fig.update_layout(
                    title="Element Trend",
                    xaxis_title="Analysis Number",
                    yaxis_title="Percentage (%)",
                    hovermode="x unified",
                    template="plotly_dark",
                )

                st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Please select a session from the sidebar")

# ============================================================================
# Page: Charge Optimization
# ============================================================================

elif page == "Charge Optimization":
    st.header("Charge Composition Optimization")

    if st.session_state.current_session:
        session = st.session_state.current_session

        st.subheader("Input Material Composition")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Scrap Composition")
            scrap_c = st.number_input("Scrap Carbon %", value=0.05, step=0.01, key="scrap_c")
            scrap_mn = st.number_input("Scrap Manganese %", value=0.3, step=0.01, key="scrap_mn")
            scrap_si = st.number_input("Scrap Silicon %", value=0.1, step=0.01, key="scrap_si")

        with col2:
            st.markdown("### DRI Composition")
            dri_c = st.number_input("DRI Carbon %", value=0.02, step=0.01, key="dri_c")
            dri_mn = st.number_input("DRI Manganese %", value=0.05, step=0.01, key="dri_mn")
            dri_si = st.number_input("DRI Silicon %", value=0.05, step=0.01, key="dri_si")

        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        with col1:
            scrap_cost = st.number_input("Scrap Cost ($/ton)", value=300, step=10)

        with col2:
            dri_cost = st.number_input("DRI Cost ($/ton)", value=450, step=10)

        with col3:
            ferroalloy_cost = st.number_input("Ferroalloy Cost ($/kg)", value=2.5, step=0.1)

        if st.button("Optimize Charge", type="primary"):
            result = optimize_charge(
                grade=session["grade"],
                target_tonnage=session["target_tonnage"],
                scrap_composition={"carbon": scrap_c, "manganese": scrap_mn, "silicon": scrap_si},
                dri_composition={"carbon": dri_c, "manganese": dri_mn, "silicon": dri_si},
                scrap_cost=scrap_cost,
                dri_cost=dri_cost,
                ferroalloy_cost=ferroalloy_cost,
            )

            st.success("✅ Optimization Complete")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Scrap %", f"{result.scrap_percentage:.1f}%")

            with col2:
                st.metric("DRI %", f"{result.dri_percentage:.1f}%")

            with col3:
                st.metric("Scrap Mass", f"{result.scrap_mass:.1f}T")

            with col4:
                st.metric("DRI Mass", f"{result.dri_mass:.1f}T")

            st.markdown("---")

            st.subheader("Ferroalloy Additions Required")

            additions_data = {
                "Ferroalloy": ["FeMn", "FeSi", "Graphite"],
                "Quantity (kg)": [
                    result.estimated_ferroalloy_addition["FeMn"],
                    result.estimated_ferroalloy_addition["FeSi"],
                    result.estimated_ferroalloy_addition["graphite"],
                ],
            }

            df_additions = pd.DataFrame(additions_data)
            st.dataframe(df_additions, use_container_width=True)

            st.markdown("---")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Estimated Cost", f"${result.estimated_cost:,.0f}")

            with col2:
                st.metric("Cost Savings", f"${result.cost_savings:,.0f}")

    else:
        st.info("Please select a session from the sidebar")

# ============================================================================
# Page: Furnace Control
# ============================================================================

elif page == "Furnace Control":
    st.header("Furnace Control & Monitoring")

    if st.session_state.current_session:
        session = st.session_state.current_session

        st.subheader("Record Furnace Parameters")

        col1, col2, col3 = st.columns(3)

        with col1:
            temperature = st.number_input("Temperature (°C)", value=1600, step=10)

        with col2:
            frequency = st.number_input("Frequency (Hz)", value=950, step=10)

        with col3:
            power = st.number_input("Power (%)", value=75, step=5, min_value=0, max_value=100)

        notes = st.text_area("Notes", height=80)

        if st.button("Record Parameters", type="primary"):
            param_id = st.session_state.db.record_furnace_parameter(
                st.session_state.current_session_id,
                temperature=temperature,
                frequency=frequency,
                power_percentage=power,
                notes=notes,
            )
            st.success(f"✅ Parameters recorded! ID: {param_id}")

        st.markdown("---")

        # Trim Adjustment
        st.subheader("Calculate Trim Adjustment")

        latest_analysis = st.session_state.db.get_latest_analysis(
            st.session_state.current_session_id
        )

        if latest_analysis:
            if st.button("Calculate Trim Adjustment", type="primary"):
                result = calculate_trim_adjustment(
                    grade=session["grade"],
                    current_analysis={
                        "carbon": latest_analysis.get("carbon"),
                        "manganese": latest_analysis.get("manganese"),
                        "silicon": latest_analysis.get("silicon"),
                    },
                    furnace_temperature=temperature,
                    total_melt_mass=session["target_tonnage"],
                )

                st.success("✅ Trim Adjustment Calculated")

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric("Frequency", f"{result.furnace_frequency} Hz")

                with col2:
                    st.metric("Power", f"{result.furnace_power}%")

                with col3:
                    st.metric("Mixing Duration", f"{result.mixing_duration} min")

                with col4:
                    st.metric("ETA to Target", f"{result.expected_time_to_target} min")

                st.markdown("---")

                st.subheader("Recommended Additions")

                for rec in result.recommendations:
                    if rec.quantity > 0:
                        st.markdown(f"""
                        **{rec.addition_type.upper()}**
                        - Quantity: {rec.quantity} kg
                        - Target Element: {rec.target_element}
                        - Expected Recovery: {rec.expected_recovery:.1f}%
                        - Reason: {rec.reason}
                        """)

        else:
            st.info("Record a chemical analysis first")

        st.markdown("---")

        # Furnace History
        st.subheader("Furnace Parameters History")

        history = st.session_state.db.get_furnace_history(
            st.session_state.current_session_id
        )

        if history:
            history_data = []
            for h in history:
                history_data.append({
                    "Time": h["recorded_at"],
                    "Temperature (°C)": h.get("temperature", 0),
                    "Frequency (Hz)": h.get("frequency", 0),
                    "Power (%)": h.get("power_percentage", 0),
                })

            df_history = pd.DataFrame(history_data)
            st.dataframe(df_history, use_container_width=True)

            # Plot trends
            if len(history) > 1:
                fig = go.Figure()

                temps = [h.get("temperature", 0) for h in reversed(history)]
                fig.add_trace(
                    go.Scatter(
                        y=temps,
                        mode="lines+markers",
                        name="Temperature",
                        yaxis="y",
                    )
                )

                powers = [h.get("power_percentage", 0) for h in reversed(history)]
                fig.add_trace(
                    go.Scatter(
                        y=powers,
                        mode="lines+markers",
                        name="Power",
                        yaxis="y2",
                    )
                )

                fig.update_layout(
                    title="Furnace Parameters Trend",
                    xaxis_title="Reading Number",
                    yaxis_title="Temperature (°C)",
                    yaxis2=dict(title="Power (%)", overlaying="y", side="right"),
                    hovermode="x unified",
                    template="plotly_dark",
                )

                st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Please select a session from the sidebar")

# ============================================================================
# Page: History & Reports
# ============================================================================

elif page == "History & Reports":
    st.header("History & Reports")

    st.subheader("All Sessions")

    all_sessions = st.session_state.db.get_all_sessions(limit=50)

    if all_sessions:
        sessions_data = []
        for s in all_sessions:
            sessions_data.append({
                "ID": s["id"],
                "Grade": s["grade"],
                "Tonnage": s["target_tonnage"],
                "Status": s["status"],
                "Created": s["created_at"],
            })

        df_sessions = pd.DataFrame(sessions_data)
        st.dataframe(df_sessions, use_container_width=True)

    else:
        st.info("No sessions found")

# ============================================================================
# Page: Settings
# ============================================================================

elif page == "Settings":
    st.header("Settings")

    st.subheader("Deepseek LLM Configuration")

    if st.session_state.llm_agent:
        st.success("✅ Deepseek LLM is connected")
    else:
        st.warning("⚠️ Deepseek LLM is not configured")

    st.markdown("""
    To configure Deepseek LLM:
    1. Create a `.env` file in the project directory
    2. Add your Deepseek API key: `DEEPSEEK_API_KEY=your_key_here`
    3. Restart the Streamlit app
    """)

    st.subheader("Database Information")

    st.markdown(f"**Database Path:** {st.session_state.db.db_path}")

    # Database Statistics
    all_sessions = st.session_state.db.get_all_sessions(limit=1000)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Sessions", len(all_sessions))

    with col2:
        active_sessions = [s for s in all_sessions if s["status"] == "melting"]
        st.metric("Active Sessions", len(active_sessions))

    with col3:
        completed_sessions = [s for s in all_sessions if s["status"] == "completed"]
        st.metric("Completed Sessions", len(completed_sessions))

# ============================================================================
# Footer
# ============================================================================

st.markdown("---")
st.markdown("""
**Steel AI Agent** - AI-Powered Steel Ingot Production Management System
- Powered by Deepseek LLM
- Built with Streamlit
- GOST 380-2005 Compliant
""")

