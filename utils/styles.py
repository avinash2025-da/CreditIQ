"""CSS styles for the CreditIQ fintech UI."""
from utils.config import COLORS

def inject_css(theme="light"):
    if theme == "dark":
        bg = f"linear-gradient(135deg, {COLORS['dark_bg']} 0%, {COLORS['dark_bg2']} 100%)"
        card_bg = COLORS['dark_card']; card_border = COLORS['dark_border']
        text_color = COLORS['dark_text']; text_light_color = COLORS['dark_text_light']
        sidebar_bg = "rgba(10, 14, 23, 0.8)"; input_bg = "rgba(255, 255, 255, 0.03)"
        code_bg = "rgba(255, 255, 255, 0.05)"; hover_bg = "rgba(255, 255, 255, 0.08)"
        # Premium soft yellow ambient shadow for dark mode
        card_shadow = "0 12px 40px rgba(0,0,0,0.18), 0 0 30px rgba(212, 169, 79, 0.05)"
        input_focus_border = "rgba(255, 255, 255, 0.25)"
    else:
        bg = f"linear-gradient(135deg, {COLORS['light_bg']} 0%, {COLORS['light_bg2']} 100%)"
        card_bg = COLORS['light_card']; card_border = COLORS['light_border']
        text_color = COLORS['light_text']; text_light_color = COLORS['light_text_light']
        sidebar_bg = "rgba(251, 250, 247, 0.8)"; input_bg = "rgba(255, 255, 255, 0.5)"
        code_bg = "rgba(241, 245, 249, 0.8)"; hover_bg = "rgba(212, 169, 79, 0.05)"
        # Soft dark shadow for light mode
        card_shadow = "0 12px 40px rgba(0,0,0,0.05), 0 0 0 1px rgba(0,0,0,0.02)"
        input_focus_border = "#cbd5e1"

    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

    #MainMenu {{visibility: visible !important;}}
    footer {{visibility: visible !important;}}
    header[data-testid="stHeader"] {{background: transparent;}}

    .stApp {{
        background: {bg}; color: {text_color}; background-attachment: fixed;
        font-family: 'Inter', sans-serif;
    }}
    [data-testid="stSidebar"] {{
        background: {sidebar_bg}; backdrop-filter: blur(24px) saturate(150%);
        -webkit-backdrop-filter: blur(24px) saturate(150%); border-right: 1px solid {card_border};
    }}

    h1, h2, h3, h4, h5, h6, .ciq-h2, .ciq-h3, .ciq-h4 {{
        font-family: 'Fraunces', serif !important; font-weight: 500 !important;
        letter-spacing: -0.02em !important; color: {text_color} !important;
    }}
    .ciq-section-title {{font-size: 2rem; margin-bottom: 8px; color: {text_color} !important;}}
    .ciq-section-sub {{color: {text_light_color}; font-size: 1rem; margin-bottom: 24px; font-weight: 400;}}
    .ciq-text {{color: {text_color} !important;}}
    .ciq-text-light {{color: {text_light_color} !important;}}
    
    .stMetric, .ciq-stat-value, code, pre {{ font-family: 'JetBrains Mono', monospace !important; }}
    .stMetric label {{ font-family: 'Inter', sans-serif !important; font-weight: 600 !important; color: {text_light_color} !important; font-size: 0.85rem !important; }}
    .stMetric [data-testid="stMetricValue"] {{ color: {text_color} !important; font-weight: 600 !important; }}

    /* Glassmorphism for Native Containers & Cards */
    div[data-testid="stVerticalBlockBorderWrapper"], .ciq-card {{
        background: {card_bg} !important; backdrop-filter: blur(24px) saturate(150%) !important;
        -webkit-backdrop-filter: blur(24px) saturate(150%) !important; border: 1px solid {card_border} !important;
        border-radius: 20px !important; box-shadow: {card_shadow} !important;
        padding: 24px !important; margin-bottom: 16px !important; color: {text_color} !important;
        transition: all 0.2s ease !important;
    }}

    /* Premium Profile Cards */
    .ciq-profile-card {{
        background: {card_bg}; backdrop-filter: blur(24px) saturate(150%);
        -webkit-backdrop-filter: blur(24px) saturate(150%); border: 1px solid {card_border};
        border-radius: 24px; box-shadow: {card_shadow};
        padding: 32px; margin-bottom: 16px; color: {text_color}; transition: all 0.3s ease;
    }}

    /* Home Page Step Cards */
    .ciq-step-card {{
        background: {card_bg}; backdrop-filter: blur(12px); border: 1px solid {card_border};
        border-radius: 16px; padding: 20px; height: 100%; text-align: center;
        box-shadow: {card_shadow}; transition: all 0.2s ease;
    }}
    .ciq-step-card:hover {{
        transform: translateY(-3px); box-shadow: 0 16px 50px rgba(0,0,0,0.2), 0 0 40px rgba(212, 169, 79, 0.1);
        border-color: {COLORS['primary']};
    }}

    .ciq-feature-card {{
        background: {card_bg}; backdrop-filter: blur(12px); border: 1px solid {card_border};
        border-radius: 16px; padding: 20px; height: 100%; margin-bottom: 16px;
        transition: all 0.2s ease; cursor: pointer; box-shadow: {card_shadow};
    }}
    .ciq-feature-card:hover {{ border-color: {COLORS['primary']}; background: {hover_bg}; transform: translateY(-2px); }}

    .ciq-kpi-card {{
        background: transparent; border: 1px solid transparent; border-radius: 16px;
        padding: 16px; text-align: center; transition: all 0.3s ease; height: 100%;
        display: flex; flex-direction: column; justify-content: center;
    }}
    .ciq-kpi-card:hover {{ background: {hover_bg}; border-color: {card_border}; }}
    .ciq-stat-value {{ font-size: 1.75rem; font-weight: 700; font-family: 'JetBrains Mono', monospace; color: {COLORS['primary']}; margin-bottom: 4px; }}
    .ciq-stat-label {{ font-size: 0.85rem; color: {text_light_color}; font-weight: 500; }}

    .ciq-result-approved {{ background: linear-gradient(135deg, #10B981 0%, #059669 100%); color: white; border-radius: 16px; padding: 40px; text-align: center; box-shadow: 0 8px 24px rgba(16,185,129,0.25); margin-bottom: 24px; }}
    .ciq-result-denied {{ background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%); color: white; border-radius: 16px; padding: 40px; text-align: center; box-shadow: 0 8px 24px rgba(239,68,68,0.25); margin-bottom: 24px; }}

    /* ChatGPT-style Chat Messages */
    .ciq-chat-msg-user {{ 
        background: #1E3A8A; color: white; padding: 16px 20px; 
        border-radius: 20px 20px 4px 20px; margin: 12px 0; max-width: 85%; margin-left: auto;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1); font-size: 0.95rem;
    }}
    .ciq-chat-msg-bot {{ 
        background: {card_bg}; color: {text_color}; padding: 16px 20px; 
        border-radius: 20px 20px 20px 4px; margin: 12px 0; max-width: 85%; 
        border: 1px solid {card_border}; box-shadow: {card_shadow}; font-size: 0.95rem;
    }}

    /* Inputs - Clean, No Yellow Outline */
    .stNumberInput > div > div > input, .stSelectbox > div > div > div, .stTextInput > div > div > input {{
        background-color: {input_bg} !important; border: 1px solid {card_border} !important;
        border-radius: 12px !important; color: {text_color} !important; font-family: 'Inter', sans-serif !important;
        transition: border-color 0.2s ease !important;
    }}
    .stNumberInput > div > div > input:focus, .stSelectbox > div > div > div:focus, .stTextInput > div > div > input:focus {{
        border: 1px solid {input_focus_border} !important; box-shadow: none !important;
    }}
    
    .stSlider > div > div > div > div:nth-child(2) {{ background: transparent !important; border: none !important; }}
    .stSlider > div > div > div > div:nth-child(2) > div {{ color: {text_color} !important; font-family: 'JetBrains Mono', monospace !important; font-weight: 600 !important; }}
    .stSlider > div > div > div > div:nth-child(2) > div::before {{ border-bottom: none !important; }}

    /* Sidebar & General Buttons - Premium Hover */
    .stButton > button {{ border-radius: 12px !important; font-family: 'Inter', sans-serif !important; font-weight: 600 !important; transition: all 0.2s ease !important; padding: 10px 20px !important; }}
    .stButton > button[kind="primary"] {{ background-color: {COLORS['primary']} !important; color: #0a0e17 !important; border: 1px solid {COLORS['primary']} !important; }}
    .stButton > button[kind="primary"]:hover {{ filter: brightness(1.05) !important; box-shadow: 0 4px 12px rgba(212, 169, 79, 0.3) !important; }}
    
    .stButton > button[kind="secondary"] {{ background-color: {card_bg} !important; color: {text_color} !important; border: 1px solid {card_border} !important; backdrop-filter: blur(8px) !important; }}
    .stButton > button[kind="secondary"]:hover {{ background-color: {hover_bg} !important; border: 1px solid {COLORS['primary']} !important; color: {text_color} !important; box-shadow: 0 0 15px rgba(212, 169, 79, 0.1) !important; }}

    /* Suggestion Chips */
    .ciq-chip {{
        background: {input_bg}; border: 1px solid {card_border}; color: {text_color};
        padding: 8px 16px; border-radius: 20px; font-size: 0.85rem; cursor: pointer;
        transition: all 0.2s ease; display: inline-block; margin: 4px;
    }}
    .ciq-chip:hover {{
        border-color: {COLORS['primary']}; background: {hover_bg}; transform: translateY(-1px);
    }}

    .stTabs > div > div > div > button {{ color: {text_light_color} !important; font-family: 'Inter', sans-serif !important; font-weight: 600 !important; }}
    .stTabs > div > div > div > button[data-baseweb="tab"][aria-selected="true"] {{ color: {COLORS['primary']} !important; }}

    .stDataFrame, .stTable {{ color: {text_color} !important; }}
    .stMarkdown table {{ color: {text_color} !important; }}
    .stMarkdown th {{ color: {text_color} !important; background-color: {input_bg} !important; border: 1px solid {card_border} !important; }}
    .stMarkdown td {{ color: {text_color} !important; background-color: {card_bg} !important; border: 1px solid {card_border} !important; }}
    
    .stCodeBlock {{ background-color: {code_bg} !important; }}
    .stAlert {{ color: {text_color} !important; }}
    .stMarkdown p {{ color: {text_color} !important; }}
    </style>
    """