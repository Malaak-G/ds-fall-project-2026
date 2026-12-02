import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import joblib
import json

st.set_page_config(layout="wide")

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

model = joblib.load("/workspaces/ds-fall-project-2026/models/model_b_logreg.joblib")

with open("/workspaces/ds-fall-project-2026/models/model_b_logreg.json", "r") as file:
    metadata = json.load(file)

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

st.dataframe(user_input)

if st.button("Calculate probability"):
    probability = model.predict_proba(user_input)[0][1]

    st.metric(
        "Estimated probability of having sought treatment",
        f"{probability:.1%}"
    )