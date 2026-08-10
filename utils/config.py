"""Central configuration for CreditIQ application."""
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"

# Files
HISTORICAL_DATA_FILE = DATA_DIR / "historical_predictions.csv"
PREDICTION_HISTORY_FILE = DATA_DIR / "prediction_history.csv"
MODEL_FILE = MODELS_DIR / "optimized_xgboost_model.pkl"
SCALER_FILE = MODELS_DIR / "robust_scaler.pkl"

# App identity
APP_NAME = "CreditIQ"
APP_TAGLINE = "AI Powered Loan Eligibility Prediction Platform"

LOGO_SVG = """
<svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M12 2L3 6V12C3 16.5 6.5 20.5 12 22C17.5 20.5 21 16.5 21 12V6L12 2Z" fill="url(#paint0_linear)" stroke="#d4a94f" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M8 11L11 14L16 8" stroke="#0a0e17" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    <defs>
        <linearGradient id="paint0_linear" x1="3" y1="2" x2="21" y2="22" gradientUnits="userSpaceOnUse">
            <stop stop-color="#e6c68a"/>
            <stop offset="1" stop-color="#d4a94f"/>
        </linearGradient>
    </defs>
</svg>
"""

COLORS = {
    "primary": "#d4a94f",           # Amber
    "primary_light": "#e6c68a",
    "secondary": "#d4a94f",         # Amber
    "success": "#4ade80",           # Emerald
    "danger": "#f87171",            # Red
    "warning": "#d4a94f",           # Amber
    "warning_light": "#e6c68a",
    "neutral": "#64748B",           # Slate gray
    
    # Dark Mode
    "dark_bg": "#0a0e17",
    "dark_bg2": "#0c1120",
    "dark_card": "rgba(255,255,255,0.055)",
    "dark_border": "rgba(255,255,255,0.12)",
    "dark_text": "#f5f3ee",
    "dark_text_light": "#aab0c0",
    
    # Light Mode
    "light_bg": "#fbfaf7",
    "light_bg2": "#f3f1ec",
    "light_card": "rgba(255,255,255,0.55)",
    "light_border": "rgba(20,20,30,0.08)",
    "light_text": "#1b1f2a",
    "light_text_light": "#5b6478",
    
    # Legacy aliases
    "card": "rgba(255,255,255,0.55)",
    "card_bg": "rgba(255,255,255,0.55)",
    "card_border": "rgba(20,20,30,0.08)",
    "text": "#1b1f2a",
    "text_light": "#5b6478",
    "background": "#fbfaf7",
    "border": "rgba(20,20,30,0.08)"
}

MODEL_FEATURES = [
    'RevolvingUtilizationOfUnsecuredLines', 'age', 'NumberOfTime30-59DaysPastDueNotWorse',
    'DebtRatio', 'MonthlyIncome', 'NumberOfOpenCreditLinesAndLoans', 'NumberOfTimes90DaysLate',
    'NumberRealEstateLoansOrLines', 'NumberOfTime60-89DaysPastDueNotWorse', 'NumberOfDependents',
    'IncomeBin_Low', 'IncomeBin_Medium', 'IncomeBin_High', 'UtilizationBin_30-60%',
    'UtilizationBin_60-90%', 'UtilizationBin_90-100%', 'UtilizationBin_>100%'
]

FEATURE_INFO = {
    "credit_score": {"title": "Credit Score", "description": "A three digit number that summarizes your credit history. Higher scores show lenders you manage credit responsibly.", "why_asked": "Banks use it as a quick snapshot of how reliably you have repaid debts in the past.", "impact": "High Impact", "tip": "Aim for 700 or above for the best approval odds."},
    "credit_utilization": {"title": "Credit Utilization", "description": "The percentage of your available credit that you are currently using.", "why_asked": "Using too much of your available credit signals that you may be overextended financially.", "impact": "High Impact", "tip": "Keep this below 30% for the strongest application."},
    "annual_income": {"title": "Annual Income", "description": "Your total yearly income before taxes, including salary, bonuses, and other regular income sources.", "why_asked": "Lenders want to confirm you earn enough to comfortably cover monthly loan payments.", "impact": "High Impact", "tip": "Include all stable, verifiable income sources."},
    "loan_amount": {"title": "Loan Amount", "description": "The total amount you would like to borrow from the lender.", "why_asked": "Banks compare the loan size to your income to judge whether repayment is realistic.", "impact": "Medium Impact", "tip": "Borrow only what you truly need to keep payments manageable."},
    "loan_term": {"title": "Loan Term", "description": "How long you plan to take to repay the loan, usually measured in months.", "why_asked": "Longer terms mean smaller monthly payments but more total interest paid over time.", "impact": "Medium Impact", "tip": "Shorter terms save money; longer terms ease monthly cash flow."},
    "home_ownership": {"title": "Home Ownership", "description": "Whether you own your home outright, have a mortgage, or rent your current residence.", "why_asked": "Owning a home indicates financial stability and gives lenders more confidence.", "impact": "Low Impact", "tip": "Even a mortgage counts as a sign of established credit history."},
    "employment_length": {"title": "Employment Length", "description": "How many years you have been working at your current job or in your current field.", "why_asked": "A steady work history shows lenders that your income is reliable and likely to continue.", "impact": "Medium Impact", "tip": "Two or more years at the same employer is viewed very positively."},
    "derogatory_marks": {"title": "Derogatory Marks", "description": "Negative items on your credit report such as late payments, collections, charge offs, or defaults.", "why_asked": "These signals warn lenders about past difficulty meeting financial obligations.", "impact": "High Impact", "tip": "Even one recent mark can significantly reduce your approval chances."}
}

DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)