from pathlib import Path
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from sidebar import style_sidebar

# Reading in the cleaned CSV file
ROOT = Path(__file__).resolve().parents[2]
df = pd.read_csv(ROOT / "data" / "processed" / "survey_clean.csv")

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

def style_chart(fig):
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#F2F2F7"),
                      title_font=dict(size=17, color="#F2F2F7"),
                      margin=dict(l=25,r=25,t=65,b=35),
                      legend=dict(bgcolor="rgba(0,0,0,0)"))
    fig.update_xaxes(gridcolor="rgba(170,160,255,0.13)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(170,160,255,0.13)", zeroline=False)
    return fig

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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
        "Female": "#AAA0FF",
        "Male": "#64D9F4",
        "Non-binary/Other" : "#FFF0A6",
        "Unknown" : "#BFC5CE"
    }
)

# Creating the age distribution chart using a histogram
plt.style.use("dark_background")

age_figure = plt.figure(figsize=(14, 5), facecolor="#222246")

sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True,
    color="#64D9F4",
    edgecolor="#000000"
)

plt.title("Age Distribution of Survey Respondents", fontsize = 22)
plt.xlabel("Age", fontsize = 16)
plt.ylabel("Number of Respondents", fontsize = 16)

ax = plt.gca()
ax.set_facecolor("#222246")
from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list("pastel", ["#AAA0FF", "#64D9F4", "#A0FFCA"])
for i, bar in enumerate(ax.patches):
    bar.set_facecolor(cmap(i / max(1, len(ax.patches)-1)))
plt.tight_layout()

# Code to print the two pie charts next to each other as columns and the histogram underneath
col1, col2 = st.columns(2)

with col1:
    gender_figure.update_traces(hole=0.58)
    st.plotly_chart(style_chart(gender_figure), use_container_width=True, theme=None)

with col2:
    treatment_figure.update_traces(hole=0.58)
    st.plotly_chart(style_chart(treatment_figure), use_container_width=True, theme=None)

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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
    st.plotly_chart(style_chart(family_figure), use_container_width=True, theme=None)

with col2:
    st.plotly_chart(style_chart(gender_figure2), use_container_width=True, theme=None)

# Display the box plot across the full page width
st.plotly_chart(style_chart(age_treatment_figure), use_container_width=True, theme=None)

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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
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
    st.plotly_chart(style_chart(benefits_figure), use_container_width=True, theme=None)

with col2:
    st.plotly_chart(style_chart(care_figure), use_container_width=True, theme=None)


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
        "Yes": "#A0FFCA",
        "No": "#FF75B5"
    },
    labels={
        selected_column: selected_feature,
        "value": "Percentage of Respondents",
        "variable": "Sought Treatment"
    }
)

workplace_figure.update_layout(height=450)

st.plotly_chart(style_chart(workplace_figure), use_container_width=True, theme=None)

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
