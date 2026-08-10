"""Data loading, generation, and persistence utilities."""
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
from utils.config import HISTORICAL_DATA_FILE, PREDICTION_HISTORY_FILE

def _generate_synthetic_history(n: int = 150) -> pd.DataFrame:
    rng = np.random.default_rng(42); rows = []
    for i in range(n):
        util = rng.choice([rng.uniform(0.01, 0.30), rng.uniform(0.30, 0.60), rng.uniform(0.60, 0.90), rng.uniform(0.90, 1.00)], p=[0.45, 0.30, 0.15, 0.10])
        age = int(rng.integers(23, 80)); late_30_59 = int(rng.choice([0, 0, 0, 0, 1, 2], p=[0.55, 0.20, 0.12, 0.06, 0.04, 0.03]))
        debt_ratio = float(rng.choice([rng.uniform(0.01, 0.20), rng.uniform(0.20, 0.50), rng.uniform(0.50, 1.00), rng.uniform(1.00, 3.00)], p=[0.50, 0.30, 0.12, 0.08]))
        monthly_income = float(rng.choice([rng.uniform(500, 3000), rng.uniform(3000, 8000), rng.uniform(8000, 20000), rng.uniform(20000, 60000)], p=[0.25, 0.45, 0.22, 0.08]))
        open_lines = int(rng.integers(1, 25)); late_90 = int(rng.choice([0, 0, 0, 1, 2, 3], p=[0.75, 0.12, 0.05, 0.04, 0.02, 0.02]))
        real_estate = int(rng.choice([0, 1, 2], p=[0.55, 0.35, 0.10])); late_60_89 = int(rng.choice([0, 0, 0, 1, 2], p=[0.80, 0.10, 0.05, 0.03, 0.02]))
        dependents = int(rng.choice([0, 0, 1, 2, 3, 4], p=[0.35, 0.20, 0.18, 0.15, 0.08, 0.04]))
        risk = (util * 0.30 + late_90 * 0.15 + late_60_89 * 0.07 + late_30_59 * 0.035 + min(debt_ratio, 1) * 0.15)
        if monthly_income < 2500: risk += 0.08
        if age < 25: risk += 0.04
        risk = float(np.clip(risk, 0.02, 0.92)); approved = risk < 0.40
        annual_income = monthly_income * 12; loan_amount = annual_income * float(rng.uniform(0.10, 0.80))
        credit_score = int(np.clip(550 + (1 - risk) * 280, 300, 850)); credit_util = round(util * 100, 1)
        employment_length = max(age - 22, 0); home_options = ["Rent", "Own", "Mortgage"]
        home = rng.choice(home_options) if real_estate == 0 else rng.choice(["Own", "Mortgage"]); derogatory = late_90 + late_60_89 + late_30_59
        grade = "A" if risk < 0.12 else "B" if risk < 0.25 else "C" if risk < 0.40 else "D" if risk < 0.55 else "E"
        ts = datetime.now() - timedelta(days=int(rng.integers(0, 120)), hours=int(rng.integers(0, 24)))
        rows.append({
            "prediction_id": f"H{i:04d}", "timestamp": ts.isoformat(), "decision": "Approved" if approved else "Denied", "approval_probability": round(1 - risk, 4),
            "credit_grade": grade, "annual_income": round(annual_income, 2), "loan_amount": round(loan_amount, 2), "loan_term": int(rng.choice([12, 24, 36, 48, 60, 72, 84])),
            "credit_score": credit_score, "credit_utilization": credit_util, "employment_length": employment_length, "home_ownership": home, "derogatory_marks": derogatory,
            "age": age, "monthly_income": round(monthly_income, 2), "debt_ratio": round(debt_ratio, 4), "revolving_utilization": round(util, 4), "open_credit_lines": open_lines,
            "real_estate_loans": real_estate, "dependents": dependents, "late_30_59": late_30_59, "late_60_89": late_60_89, "late_90": late_90,
            "risk_level": "Low Risk" if risk < 0.10 else "Moderate Risk" if risk < 0.25 else "Elevated Risk" if risk < 0.45 else "High Risk", "source": "historical"
        })
    return pd.DataFrame(rows).sort_values("timestamp").reset_index(drop=True)

def load_historical_data() -> pd.DataFrame:
    if HISTORICAL_DATA_FILE.exists():
        try:
            df = pd.read_csv(HISTORICAL_DATA_FILE)
            if len(df) > 0: return df
        except Exception: pass
    df = _generate_synthetic_history(150); df.to_csv(HISTORICAL_DATA_FILE, index=False); return df

def load_prediction_history() -> pd.DataFrame:
    if PREDICTION_HISTORY_FILE.exists():
        try: return pd.read_csv(PREDICTION_HISTORY_FILE)
        except Exception: pass
    return pd.DataFrame()

def save_prediction(record: dict):
    df_new = pd.DataFrame([record])
    if PREDICTION_HISTORY_FILE.exists():
        try: df = pd.concat([pd.read_csv(PREDICTION_HISTORY_FILE), df_new], ignore_index=True)
        except Exception: df = df_new
    else: df = df_new
    df.to_csv(PREDICTION_HISTORY_FILE, index=False)

def load_merged_dataset() -> pd.DataFrame:
    hist = load_historical_data(); user = load_prediction_history()
    if len(user) > 0:
        common = [c for c in hist.columns if c in user.columns]
        return pd.concat([hist[common], user[common]], ignore_index=True)
    return hist