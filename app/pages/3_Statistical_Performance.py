from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency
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
    '<h1 style="color: #F0F0F0;">Statistical Analysis</h1>',
    unsafe_allow_html=True
)

st.header("1. Statistical Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Categorical Variables Tested", 20)
col2.metric("Significant Associations", 14)
col3.metric("Non-Significant Associations", 6)

st.caption(
    "Statistical significance was determined using adjusted "
    "p-values below 0.05."
)

st.divider()

st.markdown(
    '<h2 style="color: #F0F0F0;">2. Strength of Associations</h2>',
    unsafe_allow_html=True
)

st.write(
    "Cramér's V measures the strength of association between "
    "categorical variables, with values ranging from 0 to 1."
)

# Creating a dataframe of the V values of the most significant characteristics
association_data = pd.DataFrame({
    "Characteristic": [
        "Work Interference",
        "Family History",
        "Care Options",
        "Mental Health Benefits",
        "Gender"
    ],
    "Cramer's V": [
        0.6874,
        0.3763,
        0.2743,
        0.2269,
        0.2039
    ]
})

# Creating a bar chart ranking the 5 strongest associations
association_figure = px.bar(
    association_data,
    x="Cramer's V",
    y="Characteristic",
    orientation="h",
    title="Five Strongest Associations with Treatment-Seeking",
    color="Characteristic",
    color_discrete_sequence=[
        "#64D9F4",
        "#AAA0FF",
        "#A0FFCA",
        "#FFF0A6",
        "#FF75B5"
    ],
    text="Cramer's V"
)

association_figure.update_layout(
    height=450,
    showlegend=False,
    yaxis_autorange="reversed",
    xaxis_range=[0, 1]
)

st.plotly_chart(style_chart(association_figure), use_container_width=True, theme=None)

st.subheader("Data Limitations")

st.markdown("""
264 out of the 1,259 respondents (21%) did not answer the work interference question. 
Only four of the respondents for this question reported seeking treatment.

Including these missing responses may inflate the strength of the association between
work interference and treatment seeking. After excluding these responses, Cramér's V
decreased from 0.69 to 0.54

However, work interference remained the characteristic most strongly associated
with treatment seeking despite this decrease.
""")

st.divider()

st.markdown('<h2 style="color: #F0F0F0;">3. Relationships Between Independent Variables</h2>',
            unsafe_allow_html=True)

st.write("This analysis examines the relationships between workplace characteristics to identify potential overlap among predictors.")

# Creating and displaying the heatmap (borrowed from "02_exploratory_data_analysis.ipynb")

ROOT = Path(__file__).resolve().parents[2]
df = pd.read_csv(ROOT / "data" / "processed" / "survey_clean.csv")

workplace_cols = [
    "benefits",
    "care_options",
    "wellness_program",
    "seek_help",
    "anonymity",
    "leave",
    "work_interfere"
]

def cramers_v(x, y):
    table = pd.crosstab(x, y)

    chi2 = chi2_contingency(table)[0]
    n = table.to_numpy().sum()
    min_dim = min(table.shape[0] - 1, table.shape[1] - 1)

    return np.sqrt(chi2 / (n * min_dim))

workplace_assoc = pd.DataFrame(
    index=workplace_cols,
    columns=workplace_cols,
    dtype=float
)

for col1 in workplace_cols:
    for col2 in workplace_cols:
        workplace_assoc.loc[col1, col2] = cramers_v(
            df[col1], df[col2]
        )

fig, ax = plt.subplots(figsize=(10, 7))

fig.patch.set_facecolor("#222246")
ax.set_facecolor("#222246")

sns.heatmap(
    workplace_assoc.astype(float),
    annot=True,
    cmap=sns.blend_palette(["#222246", "#7771C7", "#64D9F4", "#A0FFCA"], as_cmap=True),
    vmin=0,
    vmax=1,
    fmt=".2f",
    linewidths=1,
    linecolor="#222246",
    square=True,
    annot_kws={"fontsize": 12},
    ax=ax
)

ax.set_title(
    "Associations Between Workplace Variables (Cramér's V)",
    color="#F0F0F0",
    fontsize=16,
    pad=20
)

ax.tick_params(colors="#F0F0F0", labelsize=11)

plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)

colorbar = ax.collections[0].colorbar
colorbar.ax.tick_params(colors="#F0F0F0")

plt.tight_layout()
st.pyplot(fig)

st.markdown('<p style="font-size: 18px; color: #F0F0F0;"><b>Key Findings:</b></p>',
            unsafe_allow_html=True)

st.markdown("""
<ol style="color: #F0F0F0; font-size: 16px;">
    <li><b>Strongest Association:</b> Wellness programs and encouragement to seek help had the strongest association (V = 0.530).</li>
    <li><b>Other Notable Associations:</b> Mental health benefits were moderately associated with encouragement to seek help (V = 0.443) and awareness of care options (V = 0.426).</li>
    <li><b>Weakest Association:</b> Anonymity and work interference had the weakest association (V = 0.090).</li>
    <li><b>Overall Findings:</b> Workplace mental health resources generally had weak to moderate associations with one another, suggesting that employers providing one form of mental health support may also provide others.</li>
</ol>
""", unsafe_allow_html=True)

st.subheader("Multicollinearity")

st.write("""
Variance Inflation Factors (VIF) were calculated to determine 
whether the selected predictors were excessively related to one 
another. All VIF values ranged from 1.049 to 2.202, falling below 
the threshold of 5. Therefore, no concerning multicollinearity 
was identified, and all six selected predictors were retained 
for the logistic regression analysis.
""")

st.divider()

# Multivariabke analysis
st.markdown('<h2 style="color: #F0F0F0;">4. Multivariable Analysis</h2>',
            unsafe_allow_html=True)

st.write("""
Binary logistic regression was used to examine the relationship
between each selected predictor and treatment-seeking while
accounting for the other predictors in the model.

Adjusted odds ratios indicate how the odds of seeking treatment
differ between groups after accounting for these characteristics.
""")

st.markdown('<p style="font-size: 18px; color: #F0F0F0;"><b>Key Findings:</b></p>',
            unsafe_allow_html=True)

st.markdown("""
<ol style="color: #F0F0F0; font-size: 16px;">
    <li><b>Work Interference:</b> Respondents whose mental health sometimes interfered with work had 17.04 times the odds of seeking treatment compared to those whose mental health never interfered with work. Those reporting frequent interference had 30.47 times the odds.</li>
    <li><b>Family History:</b> Respondents with a family history of mental illness had 2.61 times the odds of seeking treatment compared to those without a family history.</li>
    <li><b>Workplace Resources:</b> Mental health benefits and care options remained significantly associated with higher odds of treatment-seeking.</li>
    <li><b>Gender:</b> Gender remained significantly associated with treatment-seeking after adjustment.</li>
    <li><b>Age:</b> Age was borderline statistically significant (p = 0.050).</li>
</ol>
""", unsafe_allow_html=True)

st.caption("These findings represent associations rather than causal relationships. Missing responses for work interference should also be considered when interpreting the results.")

st.divider()

st.markdown('<h2 style="color: #F0F0F0;">5. Summary of Statistical Findings</h2>',
            unsafe_allow_html=True)

st.write("""
The statistical analysis revealed that work interference, family history,
care options, mental health benefits, and gender had the strongest
associations with treatment-seeking. Further analysis of the relationships
between independent variables revealed notable associations among workplace
mental health resources, particularly wellness programs, encouragement
to seek help, benefits, and care options.

All calculated VIF values were below 5, indicating no concerning
multicollinearity among the selected predictors. After adjusting for other
predictors through logistic regression, gender, family history, work
interference, benefits, and care options remained statistically significant.

Overall, these findings highlight the importance of both personal
characteristics and workplace factors in understanding treatment-seeking
behavior. However, the observed associations do not establish causal
relationships.
""")
