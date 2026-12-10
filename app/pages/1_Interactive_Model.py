import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import joblib
import json
from sidebar import style_sidebar

st.set_page_config(layout="wide")

style_sidebar()

st.markdown("""
<style>
.stApp {background: radial-gradient(ellipse at 95% 8%, #343064 0%, transparent 40%), radial-gradient(ellipse at 0% 85%, #253c59 0%, transparent 38%), linear-gradient(135deg,#141438,#1c1c42); color:#F2F2F7;}
[data-testid="stSidebar"] {background:linear-gradient(160deg,#25254d,#171733); border-right:1px solid #45456d;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stMetric"] {background:linear-gradient(135deg,#30305b,#222344); border:1px solid #555580; border-radius:16px; padding:18px;}
[data-testid="stMetricValue"] {color:#A0FFCA;}
[data-testid="stMetricLabel"] {color:#E4E4F5;}
[data-testid="stPlotlyChart"] {background:linear-gradient(145deg,#292950,#202044); border:1px solid #41416b; border-radius:16px; padding:8px;}
[data-testid="stForm"], [data-testid="stExpander"] {background:#242448; border:1px solid #45456d; border-radius:14px;}
.stButton button, .stFormSubmitButton button, [data-testid="stPageLink"] a {background:linear-gradient(100deg,#64D9F4,#AAA0FF,#FF75B5); color:#141438 !important; border:0; border-radius:24px; font-weight:700; padding:10px 20px;}
.stButton button p, .stFormSubmitButton button p, [data-testid="stPageLink"] a p {color:#141438 !important;}
h1 {color:#F2F2F7 !important;} h2,h3 {color:#C7BFFF !important;}
hr {border-color:#41416b !important;}
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 style="color: #F0F0F0;">Interactive Model</h1>',
            unsafe_allow_html=True)

st.write("""
Explore how different combinations of personal and workplace
characteristics relate to mental health treatment-seeking using
our trained logistic regression model.

Complete the questionnaire below to generate an estimated
probability of having sought mental health treatment.
""")

st.caption("This model is intended for educational exploration, not individual assessment or clinical decision-making.")

st.divider()

from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
model = joblib.load(ROOT / "models" / "model_b_logreg.joblib")

with open(ROOT / "models" / "model_b_logreg.json", "r") as f:
    metadata = json.load(file)

with st.form("prediction_survey"):
    left, right = st.columns(2)
    with left:
        st.subheader('Personal background')
        age = st.number_input("Age", min_value=18, max_value=72)

        gender = st.radio(
            "Gender", 
            metadata["features"]["Gender"],
            horizontal=True
        )

        selfEmployed = st.radio(
            "Are you self-employed?", 
            metadata["features"]["self_employed"],
            horizontal=True
        )

        family_history = st.radio(
            "Does your family have a history of mental illness?",
            metadata["features"]["family_history"],
            horizontal=True
        )

    with right:
        st.subheader('Workplace and resources')
        company_sizes = metadata["no_employees_coding"]

        company_size = st.selectbox(
            "How many employees does the company have?",
            list(company_sizes.keys())
        )

        no_employees = company_sizes[company_size]

        remoteWork = st.radio(
            "Do you work remotely?", 
            metadata["features"]["remote_work"],
            horizontal=True
        )

        techCompany = st.radio(
            "Do you work for a tech company?", 
            metadata["features"]["tech_company"],
            horizontal=True
        )

        work_benefits = st.radio(
            "Does your employer offer mental health benefits?", 
            metadata["features"]["benefits"],
            horizontal=True
        )

        careOptions = st.radio(
            "Do you know the options for mental health care your employer provides?",
            metadata["features"]["care_options"],
            horizontal=True
        )

        wellness = st.radio(
            "Does your employer offer a wellness program?",
            metadata["features"]["wellness_program"],
            horizontal=True
        )

        seekHelp = st.radio(
            "Does your employer offer resources to seek help for mental health?",
            metadata["features"]["seek_help"],
            horizontal=True
        )

        anonymity = st.radio(
            "Is your anonymity protected if you choose to take advantage of mental health treatment resources provided by your employer?",
            metadata["features"]["anonymity"],
            horizontal=True
        )

        Leave = st.radio(
            "How difficult do you think it is to take leave for reasons related to mental health?",
            metadata["features"]["leave"]
        )

    with left:
        st.subheader('Workplace attitudes')
        mental_consequence = st.radio(
            "Do you expect negative consequences for expressing mental-health related issues at work?",
            metadata["features"]["mental_health_consequence"],
            horizontal=True
        )

        phys_consequence = st.radio(
            "Do you expect negative consequences for expressing physical-health related issues at work?",
            metadata["features"]["phys_health_consequence"],
            horizontal=True
        )

        coworkers = st.radio(
            "Would you be willing to discuss a mental health issue with your coworkers?",
            metadata["features"]["coworkers"],
            horizontal=True
        )

        supervisor = st.radio(
            "Would you be willing to discuss a mental health issue with your direct supervisor(s)?",
            metadata["features"]["supervisor"],
            horizontal=True
        )

        mentalHealthInterview = st.radio(
            "Would you bring up a mental health issue with a potential employer in an interview?",
            metadata["features"]["mental_health_interview"],
            horizontal=True
        )

        physHealthInterview = st.radio(
            "Would you bring up a physical health issue with a potential employer in an interview?",
            metadata["features"]["phys_health_interview"],
            horizontal=True
        )

        mentalVsPhysical = st.radio(
            "Does your employer take mental health as seriously as physical health?",
            metadata["features"]["mental_vs_physical"],
            horizontal=True
        )

        obsConsequence = st.radio(
            "Have you heard of or observed negative consequences for coworkers with mental health conditions in your workplace?",
            metadata["features"]["obs_consequence"],
            horizontal=True
        )

    submitted = st.form_submit_button("Calculate probability")

user_input = pd.DataFrame({
    "Age": [age],
    "Gender": [gender],
    "self_employed": [selfEmployed],
    "family_history": [family_history],
    "no_employees": [no_employees],
    "remote_work": [remoteWork],
    "tech_company": [techCompany],
    "benefits": [work_benefits],
    "care_options": [careOptions],
    "wellness_program": [wellness],
    "seek_help": [seekHelp],
    "anonymity": [anonymity],
    "leave": [Leave],
    "mental_health_consequence": [mental_consequence],
    "phys_health_consequence": [phys_consequence],
    "coworkers": [coworkers],
    "supervisor": [supervisor],
    "mental_health_interview": [mentalHealthInterview],
    "phys_health_interview": [physHealthInterview],
    "mental_vs_physical": [mentalVsPhysical],
    "obs_consequence": [obsConsequence]
})

with st.expander("Review survey responses"):
    st.dataframe(user_input)

if submitted:
    probability = model.predict_proba(user_input)[0][1]

    st.metric(
        "Estimated probability of having sought treatment",
        f"{probability:.1%}"
    )
    gauge = go.Figure(go.Indicator(mode="gauge+number", value=probability*100,
        number={"suffix":"%", "valueformat":".1f", "font":{"color":"#A0FFCA"}},
        gauge={"axis":{"range":[0,100]}, "bar":{"color":"#AAA0FF"},
               "bgcolor":"#292950", "borderwidth":0,
               "steps":[{"range":[0,100],"color":"#35355e"}]}))
    gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#F2F2F7", height=280, margin=dict(l=35,r=35,t=35,b=20))
    st.plotly_chart(gauge, use_container_width=True, theme=None)
    st.caption("Estimate of reported past treatment-seeking, not a diagnosis or a prediction of future behavior.")
