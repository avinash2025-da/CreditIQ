"""Analytics calculations for the dashboard."""
import pandas as pd
import streamlit as st
from utils.data_loader import load_merged_dataset

@st.cache_data(ttl=30)
def compute_analytics():
    df = load_merged_dataset()
    if len(df) == 0: return _empty_metrics()
    total = len(df); approved = df[df["decision"] == "Approved"]; denied = df[df["decision"] == "Denied"]
    approval_rate = (len(approved) / total * 100) if total > 0 else 0
    metrics = {
        "total_predictions": total, "approved_count": len(approved), "denied_count": len(denied), "approval_rate": round(approval_rate, 1),
        "avg_credit_score": round(df["credit_score"].mean(), 0), "avg_income": round(df["annual_income"].mean(), 0), "avg_loan_amount": round(df["loan_amount"].mean(), 0),
        "avg_utilization": round(df["credit_utilization"].mean(), 1), "avg_employment_length": round(df["employment_length"].mean(), 1),
        "avg_age": round(df["age"].mean(), 0) if "age" in df.columns else 0, "dataframe": df,
    }
    grade_order = ["A", "B", "C", "D", "E"]; grade_rows = []
    for g in grade_order:
        subset = df[df["credit_grade"] == g]
        if len(subset) > 0:
            grade_rows.append({
                "Grade": g, "Total": len(subset), "Approved": len(subset[subset["decision"] == "Approved"]), "Denied": len(subset[subset["decision"] == "Denied"]),
                "Approval Rate": f"{(len(subset[subset['decision'] == 'Approved']) / len(subset) * 100):.0f}%", "Avg Credit Score": round(subset["credit_score"].mean(), 0),
                "Avg Income": f"${subset['annual_income'].mean():,.0f}", "Avg Utilization": f"{subset['credit_utilization'].mean():.1f}%",
            })
    metrics["grade_table"] = pd.DataFrame(grade_rows)
    insights = []
    low_util = df[df["credit_utilization"] < 30]; high_util = df[df["credit_utilization"] >= 60]
    if len(low_util) > 0 and len(high_util) > 0:
        low_rate = (low_util["decision"] == "Approved").mean() * 100; high_rate = (high_util["decision"] == "Approved").mean() * 100
        insights.append(f"Applicants with utilization below 30% are approved {low_rate:.0f}% of the time, compared to only {high_rate:.0f}% for those above 60%.")
    if len(approved) > 0 and len(denied) > 0:
        inc_diff = approved["annual_income"].mean() - denied["annual_income"].mean()
        insights.append(f"Approved applicants earn on average ${inc_diff:,.0f} more per year than denied applicants.")
    if len(metrics["grade_table"]) > 0:
        best_grade = metrics["grade_table"].iloc[0]; worst_grade = metrics["grade_table"].iloc[-1]
        insights.append(f"Grade {best_grade['Grade']} applicants have a {best_grade['Approval Rate']} approval rate with an average income of {best_grade['Avg Income']}, while Grade {worst_grade['Grade']} applicants are approved only {worst_grade['Approval Rate']} of the time.")
    metrics["insights"] = insights
    return metrics

def _empty_metrics():
    return {
        "total_predictions": 0, "approved_count": 0, "denied_count": 0, "approval_rate": 0, "avg_credit_score": 0, "avg_income": 0, "avg_loan_amount": 0,
        "avg_utilization": 0, "avg_employment_length": 0, "avg_age": 0, "dataframe": pd.DataFrame(), "grade_table": pd.DataFrame(),
        "insights": ["No predictions yet. Make your first prediction to see insights here."],
    }

def build_prediction_record(result: dict, user_inputs: dict, username: str) -> dict:
    from datetime import datetime
    return {
        "prediction_id": f"U{datetime.now().strftime('%Y%m%d%H%M%S')}", "timestamp": datetime.now().isoformat(), "decision": result["decision"],
        "approval_probability": result["approval_probability"], "credit_grade": result["credit_grade"], "annual_income": user_inputs["annual_income"],
        "loan_amount": user_inputs["loan_amount"], "loan_term": user_inputs["loan_term"], "credit_score": user_inputs["credit_score"], "credit_utilization": user_inputs["credit_utilization"],
        "employment_length": user_inputs["employment_length"], "home_ownership": user_inputs["home_ownership"], "derogatory_marks": user_inputs["derogatory_marks"],
        "age": result["features"]["age"], "monthly_income": result["features"]["MonthlyIncome"], "debt_ratio": result["features"]["DebtRatio"],
        "revolving_utilization": result["features"]["RevolvingUtilizationOfUnsecuredLines"], "open_credit_lines": result["features"]["NumberOfOpenCreditLinesAndLoans"],
        "real_estate_loans": result["features"]["NumberRealEstateLoansOrLines"], "dependents": 0, "late_30_59": result["features"]["NumberOfTime30-59DaysPastDueNotWorse"],
        "late_60_89": result["features"]["NumberOfTime60-89DaysPastDueNotWorse"], "late_90": result["features"]["NumberOfTimes90DaysLate"], "risk_level": result["risk_level"], "source": f"user_{username}",
    }