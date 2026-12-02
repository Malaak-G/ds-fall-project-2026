import streamlit as st

st.set_page_config(
    page_title="Mental Health in Tech",
    layout="wide"
)

st.markdown('<h1 style="color: #F0F0F0;">Mental Health in Tech</h1>',
            unsafe_allow_html=True)

st.subheader("Understanding Mental Health Treatment-Seeking Behavior")

st.write("""
Mental health is an important aspect of employee well-being.
However, personal circumstances, workplace culture, and access
to mental health resources may all be associated with whether
individuals seek treatment.

This project explores these relationships through exploratory
data analysis, statistical analysis, and machine learning.
""")

st.divider()

st.header("Project Objective")

st.write("""
Our objective is to identify personal and workplace characteristics
associated with mental health treatment-seeking and evaluate how
well these characteristics can be used to classify reported
treatment-seeking behavior.
""")

st.divider()

st.header("About the Dataset")

col1, col2, col3 = st.columns(3)

col1.metric("Survey Respondents", "1,259")
col2.metric("Survey Year", "2014")
col3.metric("Countries Represented", 48)

st.write("""
The dataset originates from the 2014 Mental Health in Tech
Survey conducted by Open Sourcing Mental Illness (OSMI).
It contains information about respondents' demographics,
workplace environments, mental health resources, and
treatment-seeking experiences.
""")

st.markdown("[View Original Dataset](https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey)")

st.divider()

st.header("Explore the Dashboard")

st.markdown("""
**1. Exploratory Data Analysis**

Explore respondent demographics and treatment-seeking patterns
across personal and workplace characteristics.

**2. Statistical Analysis**

Examine the significance and strength of associations between
different characteristics and treatment-seeking.

**3. Model Performance**

Compare classification algorithms and identify the features
that contribute most to predictive performance.

**4. Interactive Model**

Explore estimated treatment-seeking probabilities by entering
different combinations of survey responses.
""")

st.divider()

st.header("Project Contributors")

st.markdown("""
- Emma Katz
- Malaak Ghanem
- Mohammad Bahar
- Tony Mapeke
""")

st.caption("CUNY Tech Prep | Data Science | Fall 2026")