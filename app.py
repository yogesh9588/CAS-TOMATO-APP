import sys
import streamlit as st

# Formal engineering dashboard configuration
st.set_page_config(
    page_title="Postharvest Environmental Controller",
    page_icon="??",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- INDUSTRIAL WORKBENCH CUSTOM CSS ---
st.markdown("""
    <style>
    body { background-color: #f8fafc; }
    .eng-title { font-size: 28px; font-weight: 800; color: #0f172a; font-family: 'Courier New', monospace; letter-spacing: -0.5px; margin-top: -10px; }
    .eng-subtitle { font-size: 13px; color: #475569; margin-bottom: 15px; font-family: sans-serif; }
    .telemetry-card { background-color: #0f172a; padding: 20px; border-radius: 6px; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1); border: 1px solid #1e293b; text-align: center; height: 100%; display: flex; flex-direction: column; justify-content: center; }
    .lab-section { background-color: #ffffff; padding: 15px; border-radius: 6px; border: 1px solid #e2e8f0; margin-bottom: 15px; }
    
    /* ?? Digital Tomato Custom Display Window */
    .graphic-card { background-color: #1e293b; color: white; padding: 20px; border-radius: 6px; text-align: center; font-family: monospace; }
    .dynamic-tomato { font-size: 110px; margin: 10px 0; padding: 0; line-height: 1; display: inline-block; transition: all 0.5s ease; }
    
    .alert-banner { padding: 10px 15px; border-radius: 4px; font-size: 13px; font-weight: 600; margin-bottom: 10px; font-family: monospace; }
    </style>
""", unsafe_allow_html=True)

# --- SYSTEM HEADER ---
st.markdown("<div class='eng-title'>??? TOMATO CA STORAGE ENVIRONMENTAL SIMULATOR</div>", unsafe_allow_html=True)
st.markdown("<div class='eng-subtitle'>Control Panel Interface v3.14 • Engineering Design Support Module</div>", unsafe_allow_html=True)
st.markdown("---")

# --- SIDEBAR CONTROL INPUT PANEL ---
st.sidebar.markdown("### ?? SYSTEM SETTINGS")
st.sidebar.write("Calibrate system variables:")

maturity_stage = st.sidebar.selectbox(
    "Maturity Stage Selection", 
    options=["Mature Green", "Breaker Stage", "Pink / Light Red"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Gas Fraction Setpoints**")
o2_level = st.sidebar.slider("Oxygen (O2) Concentration (%)", min_value=0.5, max_value=21.0, value=8.1, step=0.1)
co2_level = st.sidebar.slider("Carbon Dioxide (CO2) Concentration (%)", min_value=0.0, max_value=12.0, value=6.0, step=0.1)

st.sidebar.markdown("---")
st.sidebar.markdown("**Thermal Setpoint**")
temperature = st.sidebar.slider("Storage Temperature (°C)", min_value=4.0, max_value=25.0, value=12.0, step=0.5)

# ==============================================================================
# ?? NEW GRADUAL LINEAR DECAY MATHEMATICAL ENGINE
# ==============================================================================
# Base baseline allocation depending on original cell firmness state
if maturity_stage == "Mature Green":
    base_shelf_life = 45
elif maturity_stage == "Breaker Stage":
    base_shelf_life = 35
else:
    base_shelf_life = 25

# 1. Thermal Degradation Factor (Gradual loss if outside optimal 10°C - 13°C pocket)
if 10.0 <= temperature <= 13.0:
    temp_penalty = 0
else:
    temp_penalty = abs(temperature - 11.5) * 2.2  # Ticks down smoothly as you move away

# 2. Gas Concentration Deviation Factor (Gradual loss if outside optimal CA balance)
o2_deviation = abs(o2_level - 8.1) * 1.5
co2_deviation = abs(co2_level - 6.0) * 1.8
gas_penalty = o2_deviation + co2_deviation

# Calculate total final lifespan using fluid subtraction
calculated_days = base_shelf_life - temp_penalty - gas_penalty

# Hard biological boundary protection caps
if temperature < 7.5 or o2_level < 1.5:
    projected_shelf_life = 5  # Instant critical system shutdown minimum limit
else:
    projected_shelf_life = max(7, min(60, int(calculated_days)))


# --- BOUNDARY FAULT CHECKER ---
fault_alerts = []
if o2_level < 1.5:
    fault_alerts.append("<div class='alert-banner' style='background-color: #fef2f2; border-left: 5px solid #ef4444; color: #991b1b;'>[CRITICAL FAULT] ANAEROBIC FERMENTATION ACTIVE: O2 below 1.5% threshold.</div>")
if co2_level > 6.5:
    fault_alerts.append("<div class='alert-banner' style='background-color: #fff7ed; border-left: 5px solid #f97316; color: #9a3412;'>[SYSTEM WARNING] HIGH CO2 INJURY RISK: CO2 above 6.5% boundary.</div>")
if temperature < 7.5:
    fault_alerts.append(f"<div class='alert-banner' style='background-color: #eff6ff; border-left: 5px solid #3b82f6; color: #1e40af;'>[THERMAL FAULT] CHILLING INJURY CONDITIONAL MET: Temperature (" + str(temperature) + "°C) dropped below critical 7.5°C ceiling.</div>")

# --- TOMATO COLOR GLOW DIRECTION ENGINE ---
if temperature < 7.5:
    tomato_glow = "filter: drop-shadow(0 0 25px #3b82f6) saturate(0.3);"
    color_label = "?? CHILLING DAMAGE MATRIX"
    visual_desc = "Phenotypic pitting & cell matrix breakdown."
elif maturity_stage == "Mature Green":
    tomato_glow = "filter: drop-shadow(0 0 25px #22c55e) hue-rotate(90deg);"
    color_label = "?? MATURE GREEN"
    visual_desc = "Chlorophyll density: 95% | Lycopene mass: <5%"
elif maturity_stage == "Breaker Stage":
    tomato_glow = "filter: drop-shadow(0 0 25px #eab308) hue-rotate(40deg) saturate(1.2);"
    color_label = "?? BREAKER STAGE"
    visual_desc = "Initial pigment breakthrough. High CA response."
else:
    tomato_glow = "filter: drop-shadow(0 0 25px #ef4444) saturate(1.8);"
    color_label = "?? PINK / LIGHT RED"
    visual_desc = "Lycopene synthesis matrix approaching target limits."

# --- ROW 1: TELEMETRY CARD & LIVE COLOR-CHANGING TOMATO ---
col_top_left, col_top_right = st.columns([4, 3])

with col_top_left:
    st.markdown(f"""
        <div class='telemetry-card'>
            <h5 style='color: #94a3b8; font-family: monospace; text-transform: uppercase; letter-spacing: 1px; margin: 0; font-size: 14px;'>Projected System Lifespan</h5>
            <h1 style='color: #22c55e; font-size: 48px; font-family: "Courier New", monospace; margin: 10px 0;'>{projected_shelf_life} DAYS</h1>
            <p style='color: #64748b; font-size: 12px; margin: 0;'>Baseline Ambient Control Reference: 10–14 Days</p>
        </div>
    """, unsafe_allow_html=True)

with col_top_right:
    st.markdown(f"""
        <div class='graphic-card'>
            <h3 style='margin:0; color:#38bdf8; font-size:13px; letter-spacing:1px; text-transform:uppercase;'>?? CHAMBER MORPHOLOGY FEEDBACK</h3>
            <div class='dynamic-tomato' style='{tomato_glow}'>??</div>
            <br>
            <strong style='font-size:15px; color:#ffffff; letter-spacing:0.5px;'>{color_label}</strong><br>
            <span style='font-size:11px; color:#94a3b8;'>{visual_desc}</span>
        </div>
    """, unsafe_allow_html=True)


# --- ROW 2: PROCESS MATRIX & ALARM PANELS ---
col_bottom_left, col_bottom_right = st.columns([4, 3])

with col_bottom_left:
    st.markdown("<div class='lab-section'>", unsafe_allow_html=True)
    st.markdown("<h4 style='margin-top:0;'>?? Kinetic Process Telemetry Matrix</h4>", unsafe_allow_html=True)
    
    resp_kinetics = "Suppressed via Low O2 Electron Transport Dampening" if o2_level <= 9.0 else "High / Accelerated (Uninhibited Cycle Respiration)"
    ethylene_kinetics = "Competitive Interceptive Block Active" if co2_level >= 4.0 else "Autocatalytic Spike Profile Active"
    cell_wall_softening = "Suppressed (Polygalacturonase Expression Retarded)" if (temperature >= 7.5 and co2_level >= 5.0) else "Rapid Pectin Breakdown Profile"
    pigment_kinetics = "Linear Adaptation Progression" if temperature >= 10.0 else "Arrested / Halted via Cold Stress Boundary"

    st.markdown("""
    | Process Stream Metric | Simulated Real-Time System Response |
    | :--- | :--- |
    | **Respiration Profile** | """ + resp_kinetics + """ |
    | **Ethylene ($C_2H_4$) Evolution** | """ + ethylene_kinetics + """ |
    | **Protopectin Degradation Rate** | """ + cell_wall_softening + """ |
    | **Carotenoid (Lycopene) Synthesis** | """ + pigment_kinetics + """ |
    """)
    st.markdown("</div>", unsafe_allow_html=True)

with col_bottom_right:
    st.markdown("<h4 style='margin-top:0;'>?? System Alerts</h4>", unsafe_allow_html=True)
    if not fault_alerts:
        st.success("CRITICAL LIMIT CHECK: Environmental inputs are within stable biological baselines.")
    else:
        for fault in fault_alerts:
            st.markdown(fault, unsafe_allow_html=True)

st.markdown("<hr><center style='color:#94a3b8; font-size:11px; font-family:monospace;'>Atmospheric Chamber Controller Panel Interface • Status: Executing</center>", unsafe_allow_html=True)