"""Simple AI assistant logic using Cohere API."""
import os
import streamlit as st
import cohere

def _get_api_key() -> str | None:
    """Get API key from environment or Streamlit secrets."""
    api_key = os.environ.get("COHERE_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets.get("COHERE_API_KEY")
        except Exception:
            pass
    return api_key

def generate_response(user_message: str, result: dict | None, user_inputs: dict | None) -> str:
    """Generates a response using Cohere API. Answers ALL questions."""
    api_key = _get_api_key()
    
    if not api_key:
        return "⚠️ Configuration Error: No COHERE_API_KEY found. Please add it to `.streamlit/secrets.toml`."

    # 1. Build context (only if the user has run a prediction)
    context = "The user has not run a prediction yet. Answer their questions generally."
    if result and user_inputs:
        context = (
            f"User's Prediction Result:\n"
            f"- Decision: {result['decision']}\n"
            f"- Approval Probability: {result['approval_probability']*100:.0f}%\n"
            f"- Credit Grade: {result['credit_grade']}\n"
            f"- Risk Level: {result['risk_level']}\n"
            f"User's Financial Inputs:\n"
            f"- Annual Income: ${user_inputs['annual_income']:,.0f}\n"
            f"- Loan Amount: ${user_inputs['loan_amount']:,.0f}\n"
            f"- Credit Score: {user_inputs['credit_score']}\n"
            f"- Credit Utilization: {user_inputs['credit_utilization']}%\n"
            f"- Employment Length: {user_inputs['employment_length']} years\n"
            f"- Home Ownership: {user_inputs['home_ownership']}\n"
            f"- Derogatory Marks: {user_inputs['derogatory_marks']}\n"
        )

    # 2. System Prompt (Cohere calls this the preamble)
    preamble = (
        "You are CreditIQ Assistant, a friendly and knowledgeable financial expert. "
        "You MUST answer the user's question directly and clearly. "
        "If the user asks a general question (e.g., 'What is a credit score?', 'What is a prediction?', 'How do loans work?'), answer it educationally. "
        "If the user asks a personal question (e.g., 'What is my score?', 'Why was I denied?', 'How can I improve?'), use the provided context to answer specifically. "
        "Do not refuse questions. Do not mention you are an AI or a language model. Just give the best financial answer.\n\n"
        f"{context}"
    )

    # 3. Call the Cohere API
    try:
        # Initialize Cohere client
        co = cohere.Client(api_key=api_key)
        
        # Call the chat endpoint (model parameter removed to use Cohere's default latest model)
        response = co.chat(
            message=user_message,
            preamble=preamble
        )
        
        return response.text

    except Exception as e:
        # Return the EXACT error to the chat so we know what's wrong
        return f"⚠️ API Error: {str(e)}"