"""Prediction page — form, result, and AI assistant."""
import streamlit as st
from utils.config import COLORS
from utils.predictor import get_predictor
from utils.ai_explainer import explain_result
from utils.ai_chat import generate_response
from utils.analytics import build_prediction_record
from utils.data_loader import save_prediction
from utils.session import store_prediction, add_chat_message
from utils.charts import gauge_approval

def render():
    st.markdown("""<h1 class="ciq-section-title">Loan Eligibility Predictor</h1><p class="ciq-section-sub">Fill in your financial details and get an instant eligibility assessment.</p>""", unsafe_allow_html=True)
    col_form, col_chat = st.columns([3, 2], gap="large")

    with col_form:
        with st.container(border=True):
            st.markdown(f"""<div style="display: flex; align-items: center; gap: 10px; margin-bottom: 16px;"><h3 class="ciq-h3" style="margin: 0;">Your Financial Information</h3></div><p class="ciq-text-light" style="font-size: 0.9rem; margin-bottom: 24px;">All information stays on your device and is never shared.</p>""", unsafe_allow_html=True)
            st.markdown(f"""<div style="display: flex; align-items: center; gap: 8px; margin-bottom: 12px; margin-top: 8px;"><span style="font-size: 1.2rem;">💰</span><h4 class="ciq-h4" style="margin: 0;">Income & Loan Details</h4></div>""", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1: annual_income = st.number_input("Annual Income ($)", min_value=0, max_value=1_000_000, value=65000, step=1000)
            with col2: loan_amount = st.number_input("Loan Amount ($)", min_value=500, max_value=500_000, value=15000, step=500)
            col3, col4 = st.columns(2)
            with col3: loan_term = st.select_slider("Loan Term (months)", options=[12, 24, 36, 48, 60, 72, 84], value=36)
            with col4: employment_length = st.slider("Employment Length (years)", min_value=0, max_value=40, value=5)
            st.markdown("<hr style='border: 0; border-top: 1px solid rgba(128,128,128,0.2); margin: 24px 0;'>", unsafe_allow_html=True)
            st.markdown(f"""<div style="display: flex; align-items: center; gap: 8px; margin-bottom: 12px;"><span style="font-size: 1.2rem;">🎯</span><h4 class="ciq-h4" style="margin: 0;">Credit Profile</h4></div>""", unsafe_allow_html=True)
            col5, col6 = st.columns(2)
            with col5: credit_score = st.slider("Credit Score", min_value=300, max_value=850, value=700, step=5)
            with col6: credit_utilization = st.slider("Credit Utilization (%)", min_value=0, max_value=100, value=25, step=1)
            st.markdown("<hr style='border: 0; border-top: 1px solid rgba(128,128,128,0.2); margin: 24px 0;'>", unsafe_allow_html=True)
            st.markdown(f"""<div style="display: flex; align-items: center; gap: 8px; margin-bottom: 12px;"><span style="font-size: 1.2rem;">🏡</span><h4 class="ciq-h4" style="margin: 0;">Housing & History</h4></div>""", unsafe_allow_html=True)
            col7, col8 = st.columns(2)
            with col7: home_ownership = st.selectbox("Home Ownership", options=["Rent", "Own", "Mortgage"], index=0)
            with col8: derogatory_marks = st.number_input("Derogatory Marks", min_value=0, max_value=20, value=0, step=1)
            st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
            predict_clicked = st.button("Get My Prediction", width="stretch", type="primary")

    with col_chat:
        with st.container(border=True, height=700):
            # Chat Header with Clear Button
            header_col1, header_col2 = st.columns([3, 1])
            with header_col1:
                st.markdown(f"""<div style="display: flex; align-items: center; gap: 10px; margin-bottom: 16px;"><div style="width: 36px; height: 36px; border-radius: 50%; background: {COLORS['primary']}; color: #0a0e17; display: flex; align-items: center; justify-content: center; font-size: 1.2rem;">🤖</div><div><h4 class="ciq-h4" style="margin: 0;">CreditIQ Assistant</h4><p class="ciq-text-light" style="margin: 0; font-size: 0.75rem;">Ask about your result or how to improve</p></div></div>""", unsafe_allow_html=True)
            with header_col2:
                if st.button("🗑 Clear", key="clear_chat", use_container_width=True):
                    st.session_state.chat_history = []
                    st.rerun()

            # Chat Messages
            chat_container = st.container(height=480)
            with chat_container:
                if not st.session_state.get("chat_history"):
                    st.markdown("""<div class="ciq-chat-msg-bot">👋 Hi! I'm your CreditIQ Assistant. Run a prediction and then ask me anything about your result.</div>""", unsafe_allow_html=True)
                for msg in st.session_state.get("chat_history", []):
                    if msg["role"] == "user": st.markdown(f'<div class="ciq-chat-msg-user">{msg["content"]}</div>', unsafe_allow_html=True)
                    else: st.markdown(f'<div class="ciq-chat-msg-bot">{msg["content"]}</div>', unsafe_allow_html=True)
            
            # Suggestion Chips (Only show if no chat history)
            if not st.session_state.get("chat_history"):
                st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)
                suggestions = ["What is a credit score?", "Summarize my prediction", "How can I improve eligibility?", "Explain my rejection reasons"]
                chip_cols = st.columns(2)
                for i, suggestion in enumerate(suggestions):
                    with chip_cols[i % 2]:
                        if st.button(suggestion, key=f"chip_{i}"):
                            add_chat_message("user", suggestion)
                            result = st.session_state.get("prediction_result"); ui = st.session_state.get("last_inputs")
                            response = generate_response(suggestion, result, ui)
                            add_chat_message("assistant", response)
                            st.rerun()

            # Chat Input
            user_msg = st.chat_input("Ask a question...", key="chat_input_main")
            if user_msg:
                add_chat_message("user", user_msg)
                result = st.session_state.get("prediction_result"); ui = st.session_state.get("last_inputs")
                response = generate_response(user_msg, result, ui)
                add_chat_message("assistant", response)
                st.rerun()

    if predict_clicked:
        user_inputs = {"annual_income": float(annual_income), "loan_amount": float(loan_amount), "loan_term": int(loan_term), "credit_score": int(credit_score), "credit_utilization": float(credit_utilization), "employment_length": int(employment_length), "home_ownership": home_ownership, "derogatory_marks": int(derogatory_marks)}
        predictor = get_predictor(); result = predictor.predict(user_inputs)
        record = build_prediction_record(result, user_inputs, st.session_state.get("user", {}).get("username", "guest")); save_prediction(record)
        store_prediction(result, user_inputs)
        if not st.session_state.get("chat_history"): add_chat_message("assistant", f"I've analyzed your profile. Your result is **{result['decision']}** with an approval probability of {result['approval_probability']*100:.0f}%. Feel free to ask me why, or how you can improve!")
        st.rerun()

    result = st.session_state.get("prediction_result")
    if result:
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        st.markdown("""<h2 class="ciq-section-title">Your Result</h2><p class="ciq-section-sub">Here's what CreditIQ found based on your information.</p>""", unsafe_allow_html=True)
        is_approved = result["decision"] == "Approved"; banner_class = "ciq-result-approved" if is_approved else "ciq-result-denied"; icon = "✅" if is_approved else "❌"
        st.markdown(f"""<div class="{banner_class}"><div style="font-size: 3.5rem; margin-bottom: 8px;">{icon}</div><h1 style="color: white; margin-bottom: 4px; font-size: 2.5rem;">{result['decision']}</h1><p style="color: rgba(255,255,255,0.9); font-size: 1.1rem; margin-bottom: 16px;">Approval Probability: {result['approval_probability']*100:.0f}% | Credit Grade: {result['credit_grade']} | {result['risk_level']}</p></div>""", unsafe_allow_html=True)
        st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{result['approval_probability']*100:.0f}%</div><div class="ciq-stat-label">Approval Probability</div></div>""", unsafe_allow_html=True)
        with col2: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{result['credit_grade']}</div><div class="ciq-stat-label">Credit Grade</div></div>""", unsafe_allow_html=True)
        with col3: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{result['risk_level'].split()[0]}</div><div class="ciq-stat-label">Risk Level</div></div>""", unsafe_allow_html=True)
        with col4: st.markdown(f"""<div class="ciq-kpi-card"><div class="ciq-stat-value">{result['confidence']*100:.0f}%</div><div class="ciq-stat-label">Confidence</div></div>""", unsafe_allow_html=True)

        st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)
        with st.container(border=True): st.plotly_chart(gauge_approval(result["approval_probability"], st.session_state.theme), width="stretch")
        st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)
        
        explanation = explain_result(result)
        st.markdown("""<h2 class="ciq-section-title">Why You Received This Result</h2><p class="ciq-section-sub">A clear breakdown of the factors behind your prediction.</p>""", unsafe_allow_html=True)
        st.markdown(f"""<div class="ciq-card"><div style="display: flex; align-items: center; gap: 8px; margin-bottom: 12px;"><span style="font-size: 1.2rem;">📋</span><h4 class="ciq-h4" style="margin: 0;">Summary</h4></div><p class="ciq-text" style="line-height: 1.6; font-size: 0.95rem;">{explanation['summary']}</p></div>""", unsafe_allow_html=True)
        st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
        
        col_pos, col_neg = st.columns(2)
        with col_pos:
            st.markdown(f"""<div class="ciq-card" style="border-left: 4px solid {COLORS['success']}; height: 100%;"><div style="display: flex; align-items: center; gap: 8px; margin-bottom: 16px;"><span style="font-size: 1.2rem;">✅</span><h4 class="ciq-h4" style="margin: 0;">What Helped Your Application</h4></div><ul class="ciq-text" style="line-height: 1.8; padding-left: 20px; margin: 0; font-size: 0.9rem;">""", unsafe_allow_html=True)
            for p in explanation["positives"]: st.markdown(f"<li style='margin-bottom: 8px;'>{p}</li>", unsafe_allow_html=True)
            st.markdown("</ul></div>", unsafe_allow_html=True)
        with col_neg:
            st.markdown(f"""<div class="ciq-card" style="border-left: 4px solid {COLORS['danger']}; height: 100%;"><div style="display: flex; align-items: center; gap: 8px; margin-bottom: 16px;"><span style="font-size: 1.2rem;">⚠️</span><h4 class="ciq-h4" style="margin: 0;">What Reduced Your Chances</h4></div><ul class="ciq-text" style="line-height: 1.8; padding-left: 20px; margin: 0; font-size: 0.9rem;">""", unsafe_allow_html=True)
            for n in explanation["negatives"]: st.markdown(f"<li style='margin-bottom: 8px;'>{n}</li>", unsafe_allow_html=True)
            st.markdown("</ul></div>", unsafe_allow_html=True)

        st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
        st.markdown(f"""<div class="ciq-card" style="border-left: 4px solid {COLORS['primary']};"><div style="display: flex; align-items: center; gap: 8px; margin-bottom: 16px;"><span style="font-size: 1.2rem;">💡</span><h4 class="ciq-h4" style="margin: 0;">How to Improve Your Chances</h4></div><ul class="ciq-text" style="line-height: 1.8; padding-left: 20px; margin: 0; font-size: 0.9rem;">""", unsafe_allow_html=True)
        for imp in explanation["improvements"]: st.markdown(f"<li style='margin-bottom: 8px;'>{imp}</li>", unsafe_allow_html=True)
        st.markdown("</ul></div>", unsafe_allow_html=True)
        st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)
        st.markdown(f"""<div style="background: {COLORS['primary']}11; border-radius: 12px; padding: 20px; text-align: center; margin-top: 16px;"><p class="ciq-text" style="margin: 0; font-size: 0.95rem;">💬 Have questions? Use the <strong>CreditIQ Assistant</strong> on the right to chat about your result.</p></div>""", unsafe_allow_html=True)