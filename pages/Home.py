"""Home / Landing page — educates users about loan eligibility."""
import streamlit as st
from utils.config import COLORS, FEATURE_INFO
from utils.session import set_page

def render():
    st.markdown(f"""
    <div class="ciq-card" style="background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 50%, #0EA5E9 100%); border: none; color: white; text-align: center; margin-bottom: 32px; box-shadow: 0 10px 40px rgba(30,58,138,0.25);">
        <h1 style="color: white; margin-bottom: 12px;">Know Your Loan Eligibility Instantly</h1>
        <p style="color: rgba(255,255,255,0.9); font-size: 1.15rem; margin-bottom: 24px;">Find out whether you're likely to qualify for a loan in less than two minutes. No paperwork. No bank visit. No confusing financial terms.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1: st.markdown("""<div class="ciq-kpi-card"><div class="ciq-stat-value">94.2%</div><div class="ciq-stat-label">Prediction Accuracy</div></div>""", unsafe_allow_html=True)
    with col2: st.markdown("""<div class="ciq-kpi-card"><div class="ciq-stat-value">&lt; 2s</div><div class="ciq-stat-label">Prediction Time</div></div>""", unsafe_allow_html=True)
    with col3: st.markdown("""<div class="ciq-kpi-card"><div class="ciq-stat-value">8</div><div class="ciq-stat-label">Factors Analyzed</div></div>""", unsafe_allow_html=True)
    with col4: st.markdown("""<div class="ciq-kpi-card"><div class="ciq-stat-value">100%</div><div class="ciq-stat-label">Private & Secure</div></div>""", unsafe_allow_html=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns([1, 1, 2])
    with col_a:
        if st.button("Check My Eligibility →", width="stretch", type="primary"): set_page("Prediction"); st.rerun()
    with col_b:
        if st.button("View Analytics", width="stretch"): set_page("Analytics"); st.rerun()

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    st.markdown("""<h2 class="ciq-section-title">How It Works</h2><p class="ciq-section-sub">Four simple steps from start to understanding.</p>""", unsafe_allow_html=True)
    steps = [("1", "Fill Your Details", "Enter your financial information using simple fields. No jargon, no complexity."), ("2", "Click Predict", "Press one button and CreditIQ analyzes your profile instantly."), ("3", "See Your Result", "Get your eligibility status, credit grade, and approval probability in seconds."), ("4", "Understand with AI", "Chat with our assistant to understand why and how to improve your chances.")]
    cols = st.columns(4)
    for col, (num, title, desc) in zip(cols, steps):
        with col:
            # Using ciq-step-card for premium hover effect
            st.markdown(f"""<div class="ciq-step-card"><div style="width: 40px; height: 40px; border-radius: 50%; background: {COLORS['primary']}; color: #0a0e17; display: flex; align-items: center; justify-content: center; font-weight: 700; margin: 0 auto 12px auto;">{num}</div><h4 class="ciq-h4" style="margin-bottom: 8px;">{title}</h4><p class="ciq-text-light" style="font-size: 0.85rem; margin: 0;">{desc}</p></div>""", unsafe_allow_html=True)

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    st.markdown("""<h2 class="ciq-section-title">Understanding Each Factor</h2><p class="ciq-section-sub">Everything we ask you for, explained in plain English.</p>""", unsafe_allow_html=True)
    impact_colors = {"High Impact": COLORS["danger"], "Medium Impact": COLORS["warning"], "Low Impact": COLORS["success"]}
    feature_keys = list(FEATURE_INFO.keys())
    for i in range(0, len(feature_keys), 2):
        cols = st.columns(2, gap="large")
        for j, col in enumerate(cols):
            if i + j < len(feature_keys):
                key = feature_keys[i + j]; info = FEATURE_INFO[key]; impact_color = impact_colors.get(info["impact"], COLORS["neutral"])
                with col:
                    st.markdown(f"""<div class="ciq-feature-card"><div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;"><h4 class="ciq-h4" style="margin: 0;">{info['title']}</h4><span style="background: {impact_color}22; color: {impact_color}; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600;">{info['impact']}</span></div><p class="ciq-text" style="font-size: 0.9rem; margin-bottom: 10px;">{info['description']}</p><p class="ciq-text-light" style="font-size: 0.82rem; margin-bottom: 8px;"><strong>Why we ask:</strong> {info['why_asked']}</p><p style="color: {COLORS['primary']}; font-size: 0.82rem; margin: 0;"><strong>Tip:</strong> {info['tip']}</p></div>""", unsafe_allow_html=True)

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f"""<div style="text-align: center; padding: 20px 0;"><h2 class="ciq-h2" style="margin-bottom: 12px;">Ready to find out?</h2><p class="ciq-text-light" style="font-size: 1.1rem; margin-bottom: 24px;">It takes less than two minutes and could save you weeks of uncertainty.</p></div>""", unsafe_allow_html=True)
        if st.button("Start My Prediction", width="stretch", type="primary"): set_page("Prediction"); st.rerun()
