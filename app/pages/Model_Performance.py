import streamlit as st
import pandas as pd
import plotly.express as px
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

st.markdown('<h1 style="color: #F0F0F0;">Model Performance</h1>',
            unsafe_allow_html=True)

st.markdown('<h2 style="color: #F0F0F0;">1. Model Overview</h2>',
            unsafe_allow_html=True)

st.write("""
Three classification algorithms were evaluated to examine how
well demographic, personal, and workplace characteristics could
predict reported mental health treatment-seeking.
""")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Model A")
    st.metric("Respondents", 995)
    st.metric("Features", 22)
    st.write("Includes work interference and excludes respondents who did not answer that question.")

with col2:
    st.subheader("Model B")
    st.metric("Respondents", 1259)
    st.metric("Features", 21)
    st.write("Excludes work interference and retains all survey respondents.")

st.subheader("Algorithms Evaluated")

st.markdown("""
- Logistic Regression
- Random Forest
- Gradient Boosting
""")

st.caption("Both experiments used a stratified 80/20 training and testing split, cross-validation, and a majority-class baseline for comparison.")

st.divider()

st.markdown('<h2 style="color: #F0F0F0;">2. Model Performance Comparison</h2>',
            unsafe_allow_html=True)

model_a = pd.DataFrame({
    "Algorithm": ["Logistic Regression", "Random Forest", "Gradient Boosting"],
    "Accuracy": [0.759, 0.744, 0.774],
    "Precision": [0.776, 0.757, 0.777],
    "Recall": [0.874, 0.882, 0.906],
    "F1 Score": [0.822, 0.815, 0.836],
    "ROC-AUC": [0.800, 0.802, 0.815]
})

model_b = pd.DataFrame({
    "Algorithm": ["Logistic Regression", "Random Forest", "Gradient Boosting"],
    "Accuracy": [0.710, 0.690, 0.698],
    "Precision": [0.739, 0.705, 0.713],
    "Recall": [0.664, 0.672, 0.680],
    "F1 Score": [0.700, 0.688, 0.696],
    "ROC-AUC": [0.762, 0.751, 0.742]
})

metrics = ["Accuracy", "Precision", "Recall", "F1 Score", "ROC-AUC"]

model_a_long = model_a.melt(
    id_vars="Algorithm",
    value_vars=metrics,
    var_name="Metric",
    value_name="Score"
)

model_b_long = model_b.melt(
    id_vars="Algorithm",
    value_vars=metrics,
    var_name="Metric",
    value_name="Score"
)

model_colors = {
    "Logistic Regression": "#64D9F4",
    "Random Forest": "#A0FFCA",
    "Gradient Boosting": "#AAA0FF"
}

fig_a = px.bar(
    model_a_long,
    x="Metric",
    y="Score",
    color="Algorithm",
    barmode="group",
    title="Model A: Test Performance",
    color_discrete_map=model_colors
)

fig_b = px.bar(
    model_b_long,
    x="Metric",
    y="Score",
    color="Algorithm",
    barmode="group",
    title="Model B: Test Performance",
    color_discrete_map=model_colors
)

fig_a.update_layout(height=450, yaxis_range=[0, 1])
fig_b.update_layout(height=450, yaxis_range=[0, 1])

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(style_chart(fig_a), use_container_width=True, theme=None)

with col2:
    st.plotly_chart(style_chart(fig_b), use_container_width=True, theme=None)

st.caption("Model A was evaluated on 199 test respondents, while Model B was evaluated on 252 test respondents.")

st.markdown('<p style="font-size: 18px; color: #F0F0F0;"><b>Key Findings:</b></p>',
            unsafe_allow_html=True)

st.markdown("""
<ol style="color: #F0F0F0; font-size: 16px;">
    <li><b>Model A:</b> Gradient boosting achieved the highest test ROC-AUC (0.815) and accuracy (77.4%).</li>
    <li><b>Model B:</b> Logistic regression achieved the highest test ROC-AUC (0.762) and accuracy (71.0%).</li>
    <li><b>Algorithm Comparison:</b> All three algorithms performed similarly within each experiment, with relatively small differences in ROC-AUC.</li>
    <li><b>Feature Set Comparison:</b> Model A achieved higher scores overall. However, the two experiments used different respondent subsets, limiting direct comparison.</li>
</ol>
""", unsafe_allow_html=True)

st.divider()

st.markdown('<h2 style="color: #F0F0F0;">3. Feature Importance</h2>',
            unsafe_allow_html=True)

st.write("""
Permutation importance measures how much predictive performance
decreases when the values of a feature are randomly shuffled.
Larger decreases indicate greater feature importance.
""")

importance_data = pd.DataFrame({
    "Feature": [
        "Family History",
        "Care Options",
        "Gender",
        "Mental Health Benefits",
        "Observed Consequences",
        "Coworkers",
        "Mental Health Interview",
        "Company Size",
        "Mental Health Leave",
        "Physical Health Interview"
    ],
    "Importance": [
        0.1072, 0.0313, 0.0180, 0.0140, 0.0073,
        0.0060, 0.0040, 0.0033, 0.0025, 0.0021
    ]
})

importance_figure = px.bar(
    importance_data,
    x="Importance",
    y="Feature",
    orientation="h",
    title="Top 10 Features by Permutation Importance",
    color="Importance",
    color_continuous_scale=["#64D9F4", "#AAA0FF"],
    text="Importance",
    labels={"Importance": "Mean Decrease in ROC-AUC"}
)

importance_figure.update_layout(
    height=550,
    yaxis_autorange="reversed",
    coloraxis_showscale=False
)

st.plotly_chart(style_chart(importance_figure), use_container_width=True, theme=None)

st.caption("Permutation importance was calculated using Model B's random forest on the held-out test set, with 30 repetitions per feature.")

with st.expander("Understanding the Evaluation Metrics"):
    st.markdown("""
    **Accuracy:** How often the model makes a correct prediction,
    regardless of whether the respondent sought treatment.

    **Precision:** Of all respondents the model predicted had
    sought treatment, what proportion actually did?

    **Recall:** Of all respondents who actually sought treatment,
    what proportion did the model correctly identify?

    **F1 Score:** A combined measure of precision and recall.
    A high F1 score indicates that the model performs well
    on both measures.

    **ROC-AUC:** Measures how well the model distinguishes
    between respondents who sought treatment and those who
    did not, across different classification thresholds.
    A score of 0.5 represents random guessing, while a
    score of 1.0 represents perfect discrimination.
    """)

    st.caption("Higher values generally indicate better performance for all five metrics.")

st.divider()

st.markdown('<h2 style="color: #F0F0F0;">4. Summary of Modeling Findings</h2>',
            unsafe_allow_html=True)

st.write("""
The modeling results demonstrated that demographic, personal,
and workplace characteristics provide useful information for
classifying mental health treatment-seeking behavior.

Although Model A achieved higher performance scores, Model B
was preferred because it retained all 1,259 respondents and
avoided concerns associated with missing work interference
responses.

The three classification algorithms demonstrated comparable
performance. Logistic regression was selected for the
interactive dashboard because of its simplicity,
interpretability, and competitive predictive performance.

Permutation importance analysis of Model B's random forest
identified family history as the most influential feature,
followed by care options, gender, and mental health benefits.
These findings are consistent with the earlier exploratory
and statistical analyses.
""")

st.subheader("Limitations")

st.write("""
The dataset was collected in 2014 and consists predominantly
of male and US-based respondents. Additionally, the relatively
small test samples introduce uncertainty into the evaluation
metrics.

The model illustrates patterns observed within the survey
population and should not be used to predict individual
behavior or make clinical decisions.
""")
