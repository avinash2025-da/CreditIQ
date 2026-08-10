"""Generate user friendly explanations for prediction results."""

def explain_result(result: dict) -> dict:
    ui = result["user_input"]; features = result["features"]; approval_prob = result["approval_probability"]; decision = result["decision"]
    positives = []
    if ui["credit_score"] >= 700: positives.append(f"Your credit score of {ui['credit_score']} is strong and well above the typical minimum of 620.")
    if ui["credit_utilization"] < 30: positives.append(f"Your credit utilization of {ui['credit_utilization']}% is excellent. Lenders prefer to see this below 30%.")
    if ui["annual_income"] >= 60000: positives.append(f"Your annual income of ${ui['annual_income']:,.0f} provides a solid foundation for loan repayment.")
    if ui["employment_length"] >= 2: positives.append(f"With {ui['employment_length']} years at your current job, you demonstrate stable employment.")
    if ui["home_ownership"] in ("Own", "Mortgage"): positives.append(f"Owning your home ({ui['home_ownership']}) signals long-term financial stability.")
    if ui["derogatory_marks"] == 0: positives.append("You have no derogatory marks on your credit profile, which is a major positive signal.")
    if features["DebtRatio"] < 0.20: positives.append("Your debt-to-income ratio is comfortably low, leaving room for new loan payments.")

    negatives = []
    if ui["credit_score"] < 620: negatives.append(f"Your credit score of {ui['credit_score']} is below the typical minimum of 620 that most lenders require.")
    if ui["credit_utilization"] > 60: negatives.append(f"Your credit utilization of {ui['credit_utilization']}% is high. This suggests you may be over-reliant on credit.")
    if ui["annual_income"] < 30000: negatives.append(f"Your annual income of ${ui['annual_income']:,.0f} may be insufficient for the requested loan amount.")
    if ui["derogatory_marks"] > 0: negatives.append(f"You have {ui['derogatory_marks']} derogatory mark(s), which significantly impacts lender confidence.")
    if features["DebtRatio"] > 0.40: negatives.append("Your debt-to-income ratio is elevated, meaning a large share of your income already goes to debt.")
    if ui["employment_length"] < 1: negatives.append("Less than one year at your current job may raise concerns about income continuity.")
    if ui["loan_amount"] > ui["annual_income"] * 0.5: negatives.append("The requested loan amount is large relative to your annual income.")

    improvements = []
    if ui["credit_score"] < 700: improvements.append("Work on raising your credit score by paying all bills on time for the next 6 to 12 months.")
    if ui["credit_utilization"] >= 30: improvements.append(f"Reduce your credit card balances to bring utilization below 30%. Currently at {ui['credit_utilization']}%.")
    if ui["derogatory_marks"] > 0: improvements.append("Dispute any inaccurate derogatory marks and work out payment plans for legitimate ones.")
    if features["DebtRatio"] > 0.30: improvements.append("Pay down existing debts before applying to improve your debt-to-income ratio.")
    if ui["annual_income"] < 50000: improvements.append("Consider applying for a smaller loan amount or finding a co-signer with stronger income.")
    if ui["employment_length"] < 2: improvements.append("Wait until you have at least 2 years at your current job for better approval odds.")
    if not improvements: improvements.append("Your profile looks strong. Maintain your current financial habits and you should continue to qualify.")

    if decision == "Approved":
        summary = (f"Based on the information you provided, you are likely to be approved for this loan. Your approval probability is {approval_prob*100:.0f}%, which places you in credit grade {result['credit_grade']}.")
    else:
        summary = (f"Based on the information you provided, approval for this loan may be difficult at this time. Your approval probability is {approval_prob*100:.0f}%, placing you in credit grade {result['credit_grade']}. The suggestions below can help you improve your chances.")

    return {"summary": summary, "positives": positives if positives else ["No particularly strong positive factors were identified."], "negatives": negatives if negatives else ["No major concerns were identified in your profile."], "improvements": improvements}