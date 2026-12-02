import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Reading in the cleaned CSV file
df = pd.read_csv("/workspaces/ds-fall-project-2026/data/processed/survey_clean.csv")

st.set_page_config(layout="wide")

st.markdown(
    '<h1 style="color: #F0F0F0;">Exploratory Data Analysis</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<h2 style="color: #F0F0F0;">1. Respondent Overview</h2>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

# Printing out some of the information in text
col1.metric("Respondents", len(df)) # The number of respondents using the length of the dataframe
col2.metric("Median Age", df["Age"].median()) # The median age of respondents using the median function
col3.metric("Sought Treatment",
            f"{(df['treatment'] == 'Yes').mean():.1%}") # The percentage of respondents that answered yes using the mean function on the sum of boolean values

# Creating the pie chart that represents respondents who sought treatment vs those who didn't
treatment_counts = df["treatment"].value_counts().reset_index()

treatment_figure = px.pie(
    treatment_counts,
    names="treatment",
    values="count",
    title="Respondents Who Have Sought Mental Health Treatment",
    color="treatment",
    color_discrete_map={
        "Yes": "palegreen",
        "No": "plum"
    }
)

# Creating the gender distribution pie chart
gender_counts = df["Gender"].value_counts().reset_index()

gender_figure = px.pie(
    gender_counts,
    names="Gender",
    values="count",
    title="Gender Distribution of Respondents",
    color="Gender",
    color_discrete_map={
        "Female": "#B4A7E7",
        "Male": "#87CEEB",
        "Non-binary/Other" : "#FDFD96",
        "Unknown" : "#BFC5CE"
    }
)

# Creating the age distribution chart using a histogram
plt.style.use("dark_background")

age_figure = plt.figure(figsize=(14, 5), facecolor="#0E1117")

sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True,
    color="#87CEEB",
    edgecolor="#000000"
)

plt.title("Age Distribution of Survey Respondents", fontsize = 22)
plt.xlabel("Age", fontsize = 16)
plt.ylabel("Number of Respondents", fontsize = 16)

plt.tight_layout()

# Code to print the two pie charts next to each other as columns and the histogram underneath
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(gender_figure, use_container_width=True)

with col2:
    st.plotly_chart(treatment_figure, use_container_width=True)

st.divider()

st.pyplot(age_figure, use_container_width=True)

# Individual characteristics subsection

st.divider()

st.markdown(
    '<h2 style="color: #F0F0F0;">2. Individual Characteristics</h2>',
    unsafe_allow_html=True
)

# 100% stacked bar chart for family history and likelihood of seeking treatment
family_treatment = pd.crosstab(
    df["family_history"],
    df["treatment"],
    normalize="index"
) * 100

family_treatment = family_treatment.reset_index()

family_figure = px.bar(
    family_treatment,
    x="family_history",
    y=["Yes", "No"],
    barmode="stack",
    title="Treatment-Seeking by Family History",
    color_discrete_map={
        "Yes": "#FFB997",
        "No": "#B4A7E7"
    },
    labels={
        "family_history": "Family History of Mental Illness",
        "value": "Percentage of Respondents",
        "variable": "Sought Treatment"
    }
)

family_figure.update_layout(height=450)

gender_treatment2 = pd.crosstab(
    df["Gender"],
    df["treatment"],
    normalize="index"
) * 100


# Likelihood of seeking treatment by gender
gender_treatment2 = gender_treatment2.reset_index()

gender_counts = df["Gender"].value_counts()

gender_treatment2["Gender"] = gender_treatment2["Gender"].apply(
    lambda gender: f"{gender} (n={gender_counts[gender]})"
)

gender_figure2 = px.bar(
    gender_treatment2,
    x="Gender",
    y=["Yes", "No"],
    orientation="v",
    barmode="stack",
    color_discrete_map={
        "Yes": "#80CBC4",
        "No": "#EACD83"
    },
    title="Treatment-Seeking by Gender",
)

gender_figure2.update_layout(
    height=450,
    yaxis_title="Percentage of Respondents",
    legend_title_text="Sought Treatment"
)

# Age treatment distribution box plot
age_treatment_figure = px.box(
    df,
    x="treatment",
    y="Age",
    color="treatment",
    title="Age Distribution by Treatment Status",
    color_discrete_map={
        "Yes": "#91A7E8",
        "No": "#E8A0BF"
    },
    labels={
        "treatment": "Sought Treatment",
        "Age": "Age"
    }
)

age_treatment_figure.update_layout(
    height=450,
    showlegend=False
)

## Displaying the charts

# Display the two stacked bar charts side by side
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(family_figure, use_container_width=True)

with col2:
    st.plotly_chart(gender_figure2, use_container_width=True)

# Display the box plot across the full page width
st.plotly_chart(age_treatment_figure, use_container_width=True)

## Discussing key findings

st.markdown(
    '<p style="font-size: 18px; color: #F0F0F0;"><b>Key Findings:</b></p>',
    unsafe_allow_html=True
)

st.markdown("""
<ol style="color: #F0F0F0; font-size: 16px;">
    <li>
        <b>Family History:</b> A greater proportion of respondents who
        had a family history of mental illness had sought mental health
        treatment than those who did not have such a history
        (74.2% vs. 35.5%).
    </li>
    <li>
        <b>Gender:</b> A greater proportion of female respondents
        had sought mental health treatment than male respondents.
        Respondents in the Other gender category had the highest
        proportion of treatment-seeking. However, the small sample
        size of this category limits the generalizability of this finding.
    </li>
    <li>
        <b>Age:</b> The age distributions of respondents who had
        sought mental health treatment and those who had not
        were relatively similar, with only a slight difference
        in median age.
    </li>
</ol>
""", unsafe_allow_html=True)

# Workplace characteristics settings

st.divider()

st.markdown(
    '<h2 style="color: #F0F0F0;">3. Workplace Characteristics</h2>',
    unsafe_allow_html=True
)

# Mental health benefits vs. treatment
benefits_treatment = pd.crosstab(
    df["benefits"], df["treatment"], normalize="index"
) * 100

benefits_treatment = benefits_treatment.reset_index()

benefits_figure = px.bar(
    benefits_treatment,
    x="benefits",
    y=["Yes", "No"],
    barmode="stack",
    title="Treatment-Seeking by Mental Health Benefits",
    color_discrete_map={
        "Yes": "#87CEEB",
        "No": "#FDFD96"
    },
    labels={
        "benefits": "Mental Health Benefits",
        "value": "Percentage of Respondents",
        "variable": "Sought Treatment"
    }
)

benefits_figure.update_layout(height=450)


# Mental health care options vs. treatment
care_treatment = pd.crosstab(
    df["care_options"], df["treatment"], normalize="index"
) * 100

care_treatment = care_treatment.reset_index()

care_figure = px.bar(
    care_treatment,
    x="care_options",
    y=["Yes", "No"],
    barmode="stack",
    title="Treatment-Seeking by Awareness of Care Options",
    color_discrete_map={
        "Yes": "#98D8AA",
        "No": "#F4A7BB"
    },
    labels={
        "care_options": "Awareness of Care Options",
        "value": "Percentage of Respondents",
        "variable": "Sought Treatment"
    }
)

care_figure.update_layout(height=450)


# Display charts side by side
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(benefits_figure, use_container_width=True)

with col2:
    st.plotly_chart(care_figure, use_container_width=True)


# Interactive workplace characteristics chart
st.subheader("Explore Other Workplace Factors")

workplace_features = {
    "Difficulty Taking Mental Health Leave": "leave",
    "Work Interference": "work_interfere",
    "Anonymity Protection": "anonymity",
    "Wellness Programs": "wellness_program",
    "Employer Encouragement to Seek Help": "seek_help",
    "Observed Negative Consequences": "obs_consequence",
    "Mental Health Consequences": "mental_health_consequence",
    "Physical Health Consequences": "phys_health_consequence",
    "Discussion with Coworkers": "coworkers",
    "Discussion with Supervisors": "supervisor",
    "Mental Health in Job Interviews": "mental_health_interview",
    "Physical Health in Job Interviews": "phys_health_interview",
    "Mental vs. Physical Health": "mental_vs_physical",
    "Company Size": "no_employees",
    "Remote Work": "remote_work",
    "Tech Company Status": "tech_company",
    "Self-Employment": "self_employed"
}

selected_feature = st.selectbox(
    "Select a workplace factor:",
    list(workplace_features.keys())
)

selected_column = workplace_features[selected_feature]

workplace_treatment = pd.crosstab(
    df[selected_column],
    df["treatment"],
    normalize="index"
) * 100

workplace_treatment = workplace_treatment.reset_index()

workplace_figure = px.bar(
    workplace_treatment,
    y=selected_column,
    x=["Yes", "No"],
    orientation="h",
    barmode="stack",
    title=f"Treatment-Seeking by {selected_feature}",
    color_discrete_map={
        "Yes": "#FFB997",
        "No": "#B4A7E7"
    },
    labels={
        selected_column: selected_feature,
        "value": "Percentage of Respondents",
        "variable": "Sought Treatment"
    }
)

workplace_figure.update_layout(height=450)

st.plotly_chart(workplace_figure, use_container_width=True)

if selected_column == "work_interfere":
    st.caption(
        "Note: Unknown represents respondents who did not "
        "answer the work interference question. Missing responses "
        "may influence the observed relationship."
    )

# Key findings for workplace characteristics subsection
st.markdown(
    '<p style="font-size: 18px; color: #F0F0F0;"><b>Key Findings:</b></p>',
    unsafe_allow_html=True
)

st.markdown("""
<ol style="color: #F0F0F0; font-size: 16px;">
    <li>
        <b>Mental health benefits:</b> Respondents whose employers provided mental 
        health benefits had a higher rate of treatment-seeking. Those who weren't aware of 
        mental health benefits had the lowest rate. A possible reason for this is that benefits
        make treatment more financially accessible. Awareness of available benefits may also be
        important as the results suggest. An alternative explanation is that those who already
        sought treatment are more familiar with the benefits.  
    </li>
    <li>
        <b>Awareness of care options:</b> Respondents who knew about their employer's mental health 
        care options had a significantly higher rate of treatment-seeking. Employees need to know the resources
        exist and how to access them. Again, the results don't establish whether awareness preceded treatment.    
    </li>
    <li>
        <b>Difficulty taking mental health leave:</b> Respondents who reported greater difficulty seeking mental
        health leave had higher rates of treatment seeking than those who had less difficulty. People who have sought 
        treatment may be more likely to have needed mental health leave and as a result encountered difficulties 
        requesting it.  
    </li>
</ol>
""", unsafe_allow_html=True)

st.divider()

st.markdown(
    '<h2 style="color: #F0F0F0;">4. Summary of Exploratory Findings</h2>',
    unsafe_allow_html=True
)

st.markdown("""
<p style="color: #F0F0F0; font-size: 16px;">
    The findings of the survey show varying strengths of associations between characteristics 
    such as age, family history, gender, and workplace factors, and the rate of treatment-seeking. Our aim
    is to interpret these results in order to get a better understanding of factors associated with treatment-seeking. 
    Further statistical analysis will help determine the significance and strength 
    of these relationships.
</p>
""", unsafe_allow_html=True)