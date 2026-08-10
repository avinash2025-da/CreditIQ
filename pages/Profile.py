"""User profile page."""
import streamlit as st
from utils.config import COLORS
from utils.data_loader import load_prediction_history
from utils.session import logout

def render():
    user = st.session_state.get("user", {}); theme = st.session_state.get("theme", "light")
    inner_bg = "rgba(255, 255, 255, 0.5)" if theme == "light" else "rgba(255, 255, 255, 0.03)"
    st.markdown("""<h1 class="ciq-section-title">Your Profile</h1><p class="ciq-section-sub">Manage your account and view your prediction history.</p>""", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1.5], gap="large")
    with col1:
        # Premium Profile Card
        st.markdown(f"""
        <div class="ciq-profile-card">
            <div style="text-align: center; margin-bottom: 16px;">
                <div style="width: 80px; height: 80px; border-radius: 50%; background: {user.get('avatar_color', COLORS['primary'])}; color: #0a0e17; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: 700; margin: 0 auto 16px auto; border: 2px solid {COLORS['primary']};">
                    {user.get('name', 'U')[0]}
                </div>
                <h3 class="ciq-h3" style="margin-bottom: 4px;">{user.get('name', 'User')}</h3>
                <p class="ciq-text-light" style="font-size: 0.85rem;">@{user.get('username', 'user')}</p>
            </div>
            <hr style="border: 0; border-top: 1px solid {COLORS['card_border']}; margin: 16px 0;">
            <div style="display: grid; gap: 12px;">
                <div style="display: flex; justify-content: space-between;"><span class="ciq-text-light">Username</span><strong class="ciq-text">{user.get('username', 'N/A')}</strong></div>
                <div style="display: flex; justify-content: space-between;"><span class="ciq-text-light">Member Since</span><strong class="ciq-text">{user.get('login_time', 'N/A')[:10] if user.get('login_time') else 'Today'}</strong></div>
                <div style="display: flex; justify-content: space-between;"><span class="ciq-text-light">Plan</span><strong class="ciq-text">Free Tier</strong></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        # Premium Activity Card
        st.markdown(f"""
        <div class="ciq-profile-card" style="height: 100%;">
            <h4 class="ciq-h4" style="margin-bottom: 24px;">Your Activity</h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 24px;">
                <div style="text-align: center; padding: 24px 16px; background: {inner_bg}; border: 1px solid {COLORS['card_border']}; border-radius: 12px;">
                    <div style="font-size: 2rem; font-weight: 800; color: {COLORS['primary']}; font-family: 'JetBrains Mono', monospace;">0</div>
                    <div class="ciq-text-light" style="font-size: 0.8rem; margin-top: 4px;">Predictions Made</div>
                </div>
                <div style="text-align: center; padding: 24px 16px; background: {inner_bg}; border: 1px solid {COLORS['card_border']}; border-radius: 12px;">
                    <div style="font-size: 2rem; font-weight: 800; color: {COLORS['success']}; font-family: 'JetBrains Mono', monospace;">{st.session_state.get('predictions_today', 0)}</div>
                    <div class="ciq-text-light" style="font-size: 0.8rem; margin-top: 4px;">This Session</div>
                </div>
            </div>
            <p class="ciq-text-light" style="font-size: 0.9rem; text-align: center; margin: 0;">
                Your activity is stored locally and securely on your device.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("<h4 class='ciq-h4'>Privacy & Data</h4>", unsafe_allow_html=True)
        st.markdown(f"""<div style="background: {inner_bg}; border: 1px solid {COLORS['card_border']}; border-radius: 8px; padding: 16px; margin: 8px 0 16px 0;"><p class="ciq-text-light" style="margin: 0; font-size: 0.9rem;">🔒 All your prediction data is stored locally and is never sent to external servers. You can delete your history at any time.</p></div>""", unsafe_allow_html=True)
        if st.button("Clear My Prediction History", type="primary"):
            from utils.data_loader import PREDICTION_HISTORY_FILE
            if PREDICTION_HISTORY_FILE.exists(): PREDICTION_HISTORY_FILE.unlink()
            st.success("Your prediction history has been cleared."); st.rerun()
    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
    if st.button("Sign Out", type="primary", width="stretch"): logout(); st.rerun()