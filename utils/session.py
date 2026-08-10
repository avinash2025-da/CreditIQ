"""Session state management for CreditIQ."""
import streamlit as st
from datetime import datetime

def init_session():
    defaults = {
        "authenticated": False, "user": None, "current_page": "Home",
        "prediction_result": None, "last_inputs": None, "chat_history": [],
        "predictions_today": 0, "theme": "light", "analytics_cache": None
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def login(username: str):
    st.session_state["authenticated"] = True
    st.session_state["user"] = {"username": username, "name": username.title(), "login_time": datetime.now().isoformat(), "avatar_color": "#d4a94f"}
    st.session_state["current_page"] = "Home"

def logout():
    keys_to_clear = ["authenticated", "user", "prediction_result", "last_inputs", "chat_history"]
    for key in keys_to_clear:
        if key in st.session_state: del st.session_state[key]
    init_session()

def set_page(page_name: str): st.session_state["current_page"] = page_name

def add_chat_message(role: str, content: str):
    st.session_state["chat_history"].append({"role": role, "content": content, "timestamp": datetime.now().isoformat()})

def store_prediction(result: dict, user_inputs: dict):
    st.session_state["prediction_result"] = result
    st.session_state["last_inputs"] = user_inputs
    st.session_state["predictions_today"] += 1
    st.session_state["analytics_cache"] = None