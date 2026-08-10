"""Analytics dashboard with interactive charts and insights."""
import streamlit as st
import pandas as pd
from utils.config import COLORS
from utils.analytics import compute_analytics
from utils.charts import (approval_donut, credit_grade_bar, utilization_vs_approval, income_by_grade, factors_comparison)

def render():
    st.markdown("""<h1 class="ciq-section-title">Loan Prediction Analytics</h1><p class="ciq-section-sub">Explore trends and insights from all predictions made through CreditIQ.</p>""", unsafe_allow_html=True)
    metrics = compute_analytics(); df = metrics["dataframe"]; theme = st.session_state.get("theme", "light")
    if len(df) == 0: st.info("No data available yet. Make a prediction to start building your analytics."); return

    col1, col2, col3, col4 = st.columns(4)
    with col1: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{metrics['approval_rate']}%</div><div class="ciq-stat-label">Overall Approval Rate</div></div>""", unsafe_allow_html=True)
    with col2: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">${metrics['avg_loan_amount']:,.0f}</div><div class="ciq-stat-label">Avg. Requested Loan</div></div>""", unsafe_allow_html=True)
    with col3: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{metrics['avg_credit_score']:.0f}</div><div class="ciq-stat-label">Average Credit Score</div></div>""", unsafe_allow_html=True)
    with col4: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{metrics['avg_utilization']:.1f}%</div><div class="ciq-stat-label">Average Utilization</div></div>""", unsafe_allow_html=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a: 
        with st.container(border=True): st.plotly_chart(approval_donut(df, theme), width="stretch")
    with col_b: 
        with st.container(border=True): st.plotly_chart(credit_grade_bar(df, theme), width="stretch")

    col_c, col_d = st.columns(2)
    with col_c: 
        with st.container(border=True): st.plotly_chart(utilization_vs_approval(df, theme), width="stretch")
    with col_d: 
        with st.container(border=True): st.plotly_chart(income_by_grade(df, theme), width="stretch")

    user_row = None
    if st.session_state.get("prediction_result"):
        ui = st.session_state["last_inputs"]
        user_row = pd.DataFrame([{"credit_score": ui["credit_score"], "annual_income": ui["annual_income"], "credit_utilization": ui["credit_utilization"], "employment_length": ui["employment_length"], "derogatory_marks": ui["derogatory_marks"]}])
    with st.container(border=True): st.plotly_chart(factors_comparison(df, user_row, theme), width="stretch")

    st.markdown("""<h2 class="ciq-section-title">Breakdown by Credit Grade</h2><p class="ciq-section-sub">How applicants in each grade category compare.</p>""", unsafe_allow_html=True)
    if len(metrics["grade_table"]) > 0: st.dataframe(metrics["grade_table"], width="stretch", hide_index=True)

    st.markdown(f"""<div class="ciq-card" style="display: flex; flex-direction: column; justify-content: center; border-left: 4px solid {COLORS['primary']};"><h4 class="ciq-h4" style="margin-bottom: 16px;">Key Insights from the Data</h4>""", unsafe_allow_html=True)
    for insight in metrics["insights"]: st.markdown(f"<p class='ciq-text' style='line-height: 1.6; margin-bottom: 8px;'>• {insight}</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)