"""CreditIQ — Main application entry point with login screen."""
import streamlit as st
from utils.session import init_session, login, logout
from utils.styles import inject_css
from utils.config import APP_NAME, APP_TAGLINE, COLORS, LOGO_SVG

st.set_page_config(page_title=f"{APP_NAME} — {APP_TAGLINE}", page_icon="🏦", layout="wide", initial_sidebar_state="expanded")
init_session()
if "theme" not in st.session_state: st.session_state.theme = "light"
st.markdown(inject_css(st.session_state.theme), unsafe_allow_html=True)

def render_login():
    st.markdown("<div style='height: 5vh;'></div>", unsafe_allow_html=True)
    col_left, col_right = st.columns([1.2, 1], gap="large")
    with col_left:
        left_html = f"""
        <div style="padding: 40px 20px;">
            <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 32px;">{LOGO_SVG}<h1 class="ciq-h2" style="font-size: 2rem; margin: 0;">{APP_NAME}</h1></div>
            <h2 class="ciq-h2" style="font-size: 2.5rem; line-height: 1.2; margin-bottom: 16px;">Smarter Lending Decisions<br>Powered by Artificial Intelligence</h2>
            <p class="ciq-text-light" style="font-size: 1.1rem; line-height: 1.6; margin-bottom: 32px;">CreditIQ helps individuals and financial institutions make faster, more informed loan eligibility assessments using advanced machine learning and intelligent risk analysis.</p>
            <div class="ciq-card">
                <h4 class="ciq-h4" style="margin-bottom: 16px;">Why CreditIQ?</h4>
                <ul class="ciq-text" style="line-height: 1.8; padding-left: 20px; font-size: 0.95rem;">
                    <li><strong>AI-powered loan eligibility prediction</strong></li>
                    <li><strong>Instant credit risk assessment</strong></li>
                    <li><strong>Transparent approval insights</strong></li>
                    <li><strong>Personalized improvement recommendations</strong></li>
                    <li><strong>Secure and privacy-focused platform</strong></li>
                    <li><strong>Modern, intelligent financial decision support</strong></li>
                </ul>
            </div>
            <p class="ciq-text" style="font-size: 1.1rem; font-weight: 600;">Start your journey toward smarter financial decisions with confidence.</p>
        </div>
        """
        st.markdown(left_html.replace('\n', '').replace('    ', ''), unsafe_allow_html=True)
    with col_right:
        st.markdown("<div style='padding: 40px 10px;'>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(f"""<h3 class="ciq-h3" style="margin-bottom: 8px;">Get Started</h3><p class="ciq-text-light" style="margin-bottom: 24px;">Sign in or create your account to continue.</p>""", unsafe_allow_html=True)
            tab_login, tab_register = st.tabs(["Sign In", "Create Account"])
            with tab_login:
                username = st.text_input("Username", key="login_user", placeholder="Enter your username")
                password = st.text_input("Password", type="password", key="login_pass", placeholder="Enter your password")
                st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
                if st.button("Sign In", width="stretch", type="primary"):
                    if username.strip(): login(username.strip()); st.rerun()
                    else: st.warning("Please enter a username.")
            with tab_register:
                new_user = st.text_input("Choose a username", key="reg_user", placeholder="Pick a username")
                new_pass = st.text_input("Create password", type="password", key="reg_pass", placeholder="Create a strong password")
                st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
                if st.button("Create Account", width="stretch", type="primary"):
                    if new_user.strip(): login(new_user.strip()); st.rerun()
                    else: st.warning("Please choose a username.")
        st.markdown("</div>", unsafe_allow_html=True)

def render_main_app():
    from utils.session import set_page
    user = st.session_state.get("user", {}); current = st.session_state.get("current_page", "Home")
    with st.sidebar:
        sidebar_header = f'<div style="display: flex; align-items: center; gap: 12px; padding: 16px 0;">{LOGO_SVG}<div style="display: flex; flex-direction: column; justify-content: center;"><h2 class="ciq-h2" style="margin: 0; line-height: 1.1; font-size: 1.4rem;">{APP_NAME}</h2><p class="ciq-text-light" style="margin: 2px 0 0 0; font-size: 0.7rem;">{APP_TAGLINE}</p></div></div>'
        st.markdown(sidebar_header, unsafe_allow_html=True); st.divider()
        pages = {"Home": "🏠", "Prediction": "🎯", "Analytics": "📊", "Profile": "👤"}
        for page_name, icon in pages.items():
            if st.button(f"{icon}  {page_name}", key=f"nav_{page_name}", width="stretch", type="primary" if current == page_name else "secondary"): set_page(page_name); st.rerun()
        st.divider()
        theme_icon = "🌙" if st.session_state.theme == "light" else "☀️"
        if st.button(f"{theme_icon} Toggle Theme", width="stretch"): st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"; st.rerun()
        st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True); st.divider()
        user_html = f'<div style="display: flex; align-items: center; gap: 12px;"><div style="width: 36px; height: 36px; border-radius: 50%; background: {user.get("avatar_color", COLORS["primary"])}; color: #0a0e17; display: flex; align-items: center; justify-content: center; font-weight: 700;">{user.get("name", "U")[0]}</div><div style="display: flex; flex-direction: column;"><div class="ciq-text" style="font-weight: 600; font-size: 0.9rem;">{user.get("name", "User")}</div><div class="ciq-text-light" style="font-size: 0.75rem;">{user.get("username", "")}</div></div></div>'
        st.markdown(user_html, unsafe_allow_html=True)
        st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
        if st.button("Sign Out", width="stretch"): logout(); st.rerun()

    if current == "Home": from pages.Home import render; render()
    elif current == "Prediction": from pages.Prediction import render; render()
    elif current == "Analytics": from pages.Analytics import render; render()
    elif current == "Profile": from pages.Profile import render; render()

if st.session_state.get("authenticated"): render_main_app()
else: render_login()