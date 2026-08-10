"""Plotly chart factory functions."""
import plotly.graph_objects as go
import pandas as pd
from utils.config import COLORS

def _base_layout(theme, **kwargs):
    text_color = "#F8FAFC" if theme == "dark" else "#0F172A"
    grid_color = "rgba(255,255,255,0.1)" if theme == "dark" else "rgba(0,0,0,0.05)"
    base = dict(
        margin=dict(l=10, r=10, t=60, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans, sans-serif", size=13, color=text_color),
        xaxis=dict(showgrid=False, zeroline=False, showline=False, showticklabels=True, tickfont=dict(color=text_color)),
        yaxis=dict(showgrid=True, gridcolor=grid_color, zeroline=False, showline=False, showticklabels=True, tickfont=dict(color=text_color)),
        hovermode="closest", hoverlabel=dict(bgcolor="#1E3A8A", font=dict(size=13, family="Plus Jakarta Sans", color="white")),
        legend=dict(font=dict(color=text_color))
    )
    base.update(kwargs)
    return base

def approval_donut(df: pd.DataFrame, theme: str):
    counts = df["decision"].value_counts()
    fig = go.Figure(go.Pie(labels=counts.index, values=counts.values, hole=0.70, marker=dict(colors=[COLORS["success"], COLORS["danger"]], line=dict(color="rgba(0,0,0,0)", width=2)), textinfo='label+percent', textfont=dict(color="white", size=14)))
    fig.update_layout(**_base_layout(theme, title="<b>Overall Decision Split</b><br><sup>Approved vs. Denied Predictions</sup>"))
    return fig

def credit_grade_bar(df: pd.DataFrame, theme: str):
    grade_order = ["A", "B", "C", "D", "E"]; grade_counts = df["credit_grade"].value_counts().reindex(grade_order, fill_value=0)
    colors = [COLORS["success"], COLORS["primary_light"], COLORS["warning"], COLORS["danger"], "#6c757d"]
    fig = go.Figure(go.Bar(x=grade_counts.index, y=grade_counts.values, marker=dict(color=colors, line=dict(color="rgba(0,0,0,0)", width=0)), text=grade_counts.values, textposition="outside", textfont=dict(size=14, color=COLORS["primary"]), width=0.5))
    layout_kwargs = _base_layout(theme, title="<b>Predictions by Credit Grade</b><br><sup>A = Excellent, E = High Risk</sup>")
    layout_kwargs["yaxis"] = dict(showgrid=False, zeroline=False, showline=False, showticklabels=False, title="Number of Applicants")
    layout_kwargs["xaxis"] = dict(title="Credit Grade")
    fig.update_layout(**layout_kwargs)
    return fig

def utilization_vs_approval(df: pd.DataFrame, theme: str):
    bins = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]; labels = ["0-10%", "10-20%", "20-30%", "30-40%", "40-50%", "50-60%", "60-70%", "70-80%", "80-90%", "90-100%"]
    df = df.copy(); df["util_bin"] = pd.cut(df["credit_utilization"], bins=bins, labels=labels, right=False)
    grouped = df.groupby("util_bin", observed=True)["decision"].apply(lambda x: (x == "Approved").mean() * 100).reset_index(name="approval_rate")
    fig = go.Figure(go.Bar(x=grouped["util_bin"], y=grouped["approval_rate"], marker=dict(color=COLORS["secondary"], line=dict(color="rgba(0,0,0,0)", width=0)), text=grouped["approval_rate"].round(0).astype(int).astype(str) + "%", textposition="outside", textfont=dict(size=12, color=COLORS["secondary"]), width=0.5))
    layout_kwargs = _base_layout(theme, title="<b>Approval Rate by Utilization</b><br><sup>How credit usage affects approval odds</sup>")
    layout_kwargs["yaxis"] = dict(showgrid=False, zeroline=False, showline=False, showticklabels=False, title="Approval Rate (%)")
    layout_kwargs["xaxis"] = dict(title="Credit Utilization Range")
    fig.update_layout(**layout_kwargs)
    return fig

def income_by_grade(df: pd.DataFrame, theme: str):
    grade_order = ["A", "B", "C", "D", "E"]; grouped = df.groupby("credit_grade")["annual_income"].mean().reindex(grade_order)
    fig = go.Figure(go.Bar(x=grouped.index, y=grouped.values, marker=dict(color=COLORS["primary"], line=dict(color="rgba(0,0,0,0)", width=0)), text=["$" + f"{v:,.0f}" for v in grouped.values], textposition="outside", textfont=dict(size=12, color=COLORS["primary"]), width=0.5))
    layout_kwargs = _base_layout(theme, title="<b>Average Income by Grade</b><br><sup>Mean annual income for each credit tier</sup>")
    layout_kwargs["yaxis"] = dict(showgrid=False, zeroline=False, showline=False, showticklabels=False, title="Average Income ($)")
    layout_kwargs["xaxis"] = dict(title="Credit Grade")
    fig.update_layout(**layout_kwargs)
    return fig

def factors_comparison(df: pd.DataFrame, user_row: pd.DataFrame, theme: str):
    approved = df[df["decision"] == "Approved"]; denied = df[df["decision"] == "Denied"]
    categories = ["Credit Score", "Income", "Low Util", "Stability", "Clean Hist"]
    app_vals = [approved["credit_score"].mean()/850*100, min(approved["annual_income"].mean()/100000*100, 100), (100 - approved["credit_utilization"].mean()), approved["employment_length"].mean()/20*100, max(100 - approved["derogatory_marks"].mean()*20, 0)]
    den_vals = [denied["credit_score"].mean()/850*100, min(denied["annual_income"].mean()/100000*100, 100), (100 - denied["credit_utilization"].mean()), denied["employment_length"].mean()/20*100, max(100 - denied["derogatory_marks"].mean()*20, 0)]
    fig = go.Figure()
    fig.add_trace(go.Bar(name='Approved', x=categories, y=app_vals, marker_color=COLORS["success"], text=[f"{v:.0f}" for v in app_vals], textposition="auto"))
    fig.add_trace(go.Bar(name='Denied', x=categories, y=den_vals, marker_color=COLORS["danger"], text=[f"{v:.0f}" for v in den_vals], textposition="auto"))
    layout_kwargs = _base_layout(theme, title="<b>Factor Profile Comparison</b><br><sup>Approved vs Denied applicant averages (0-100 scale)</sup>")
    layout_kwargs["yaxis"] = dict(showgrid=True, title="Normalized Score (0-100)", range=[0, 100])
    layout_kwargs["barmode"] = "group"
    fig.update_layout(**layout_kwargs)
    return fig

def gauge_approval(prob: float, theme: str):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=prob * 100, domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Approval Probability", 'font': {'size': 16, 'color': '#64748B', 'family': 'Plus Jakarta Sans'}},
        number={'suffix': "%", 'font': {'size': 42, 'color': '#1E3A8A', 'family': 'Plus Jakarta Sans'}},
        gauge={
            'axis': {'range': [0, 100], 'showticklabels': False, 'tickwidth': 1},
            'bar': {'color': "#1E3A8A", 'thickness': 0.35},
            'steps': [
                {'range': [0, 40], 'color': 'rgba(239, 68, 68, 0.65)'},
                {'range': [40, 60], 'color': 'rgba(245, 158, 11, 0.65)'},
                {'range': [60, 100], 'color': 'rgba(16, 185, 129, 0.65)'},
            ],
            'borderwidth': 2, 'bordercolor': "rgba(255,255,255,0.4)",
            'threshold': {'line': {'color': "#0F172A", 'width': 4}, 'thickness': 0.85, 'value': prob * 100}
        }
    ))
    fig.update_layout(**_base_layout(theme, height=240))
    return fig