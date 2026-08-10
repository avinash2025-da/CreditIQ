"""Loan eligibility prediction engine."""
import numpy as np
import pandas as pd
import pickle
import warnings
import streamlit as st
from utils.config import MODEL_FILE, SCALER_FILE, MODEL_FEATURES

class LoanPredictor:
    def __init__(self):
        self.model = None; self.scaler = None; self.use_real_model = False
        self._load_model()

    def _load_model(self):
        try:
            if MODEL_FILE.exists():
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    with open(MODEL_FILE, "rb") as f: self.model = pickle.load(f)
                    if SCALER_FILE.exists():
                        with open(SCALER_FILE, "rb") as f: self.scaler = pickle.load(f)
                    self.use_real_model = True
        except Exception: self.use_real_model = False

    def transform_input(self, user_input: dict) -> dict:
        annual_income = float(user_input["annual_income"]); loan_amount = float(user_input["loan_amount"])
        loan_term = int(user_input["loan_term"]); credit_score = int(user_input["credit_score"])
        credit_util_pct = float(user_input["credit_utilization"]) / 100.0
        employment_length = int(user_input["employment_length"]); home_ownership = user_input["home_ownership"]
        derogatory_marks = int(user_input["derogatory_marks"])

        monthly_income = annual_income / 12.0; age = max(22 + employment_length, 22)
        monthly_loan_payment = loan_amount / max(loan_term, 1)
        debt_ratio = monthly_loan_payment / monthly_income if monthly_income > 0 else 0

        num_90_late = min(derogatory_marks, 5); remaining = max(derogatory_marks - 5, 0)
        num_60_89_late = min(remaining, 3); remaining = max(remaining - 3, 0)
        num_30_59_late = min(remaining, 2)
        num_real_estate = 1 if home_ownership in ("Own", "Mortgage") else 0
        
        if credit_score >= 750: open_lines = 12
        elif credit_score >= 680: open_lines = 9
        elif credit_score >= 600: open_lines = 6
        else: open_lines = 4

        income_low = monthly_income < 3400; income_medium = 3400 <= monthly_income < 8200; income_high = monthly_income >= 8200
        util = min(credit_util_pct, 1.1)
        util_30_60 = 0.30 <= util < 0.60; util_60_90 = 0.60 <= util < 0.90; util_90_100 = 0.90 <= util <= 1.00; util_gt_100 = util > 1.00

        return {
            "RevolvingUtilizationOfUnsecuredLines": util, "age": age, "NumberOfTime30-59DaysPastDueNotWorse": num_30_59_late, "DebtRatio": debt_ratio,
            "MonthlyIncome": monthly_income, "NumberOfOpenCreditLinesAndLoans": open_lines, "NumberOfTimes90DaysLate": num_90_late, "NumberRealEstateLoansOrLines": num_real_estate,
            "NumberOfTime60-89DaysPastDueNotWorse": num_60_89_late, "NumberOfDependents": 0, "IncomeBin_Low": income_low, "IncomeBin_Medium": income_medium, "IncomeBin_High": income_high,
            "UtilizationBin_30-60%": util_30_60, "UtilizationBin_60-90%": util_60_90, "UtilizationBin_90-100%": util_90_100, "UtilizationBin_>100%": util_gt_100,
        }

    def _heuristic_risk(self, f: dict) -> float:
        risk = 0.04; util = f["RevolvingUtilizationOfUnsecuredLines"]
        if util > 1.0: risk += 0.32
        elif util > 0.90: risk += 0.26
        elif util > 0.60: risk += 0.16
        elif util > 0.30: risk += 0.07

        risk += f["NumberOfTimes90DaysLate"] * 0.13; risk += f["NumberOfTime60-89DaysPastDueNotWorse"] * 0.07; risk += f["NumberOfTime30-59DaysPastDueNotWorse"] * 0.035
        dr = f["DebtRatio"]
        if dr > 1.0: risk += 0.18
        elif dr > 0.5: risk += 0.10
        elif dr > 0.25: risk += 0.05

        mi = f["MonthlyIncome"]
        if mi < 2500: risk += 0.08
        elif mi > 9000: risk -= 0.04
        if f["age"] < 25: risk += 0.04
        if f["NumberRealEstateLoansOrLines"] > 0: risk -= 0.02
        return float(max(0.01, min(0.95, risk)))

    def predict(self, user_input: dict) -> dict:
        features = self.transform_input(user_input)
        if self.use_real_model:
            try:
                X = pd.DataFrame([features])[MODEL_FEATURES]
                if self.scaler is not None: X = self.scaler.transform(X)
                risk_proba = float(self.model.predict_proba(X)[0, 1])
            except Exception: risk_proba = self._heuristic_risk(features)
        else: risk_proba = self._heuristic_risk(features)

        approval_prob = 1.0 - risk_proba
        decision = "Approved" if approval_prob >= 0.60 else "Denied"
        if approval_prob >= 0.85: grade = "A"
        elif approval_prob >= 0.70: grade = "B"
        elif approval_prob >= 0.55: grade = "C"
        elif approval_prob >= 0.40: grade = "D"
        else: grade = "E"
        
        if risk_proba < 0.10: risk_level = "Low Risk"
        elif risk_proba < 0.25: risk_level = "Moderate Risk"
        elif risk_proba < 0.45: risk_level = "Elevated Risk"
        else: risk_level = "High Risk"
        
        confidence = round(abs(approval_prob - 0.5) * 2, 3)
        return {
            "decision": decision, "approval_probability": round(approval_prob, 4), "delinquency_probability": round(risk_proba, 4), "confidence": confidence,
            "risk_level": risk_level, "credit_grade": grade, "features": features, "user_input": user_input, "model_used": "trained_xgboost" if self.use_real_model else "heuristic_engine",
        }

@st.cache_resource
def get_predictor(): return LoanPredictor()