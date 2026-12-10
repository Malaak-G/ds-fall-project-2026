import streamlit as st
import pandas as pd
from pathlib import Path
from sidebar import style_sidebar

st.set_page_config(page_title='Mental Health in Tech', layout='wide')

style_sidebar()

st.markdown('''
<style>
.stApp {background:radial-gradient(ellipse at 90% 5%,#393260 0%,transparent 42%),radial-gradient(ellipse at 0% 85%,#263e60 0%,transparent 42%),linear-gradient(135deg,#141438,#20204a);color:#F2F2F7;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stSidebar"] {background:linear-gradient(160deg,#302951,#171733);border-right:1px solid #514a78;}
[data-testid="stSidebarNav"] a {border-radius:12px;margin-bottom:6px;}
[data-testid="stSidebarNav"] a[aria-current="page"] {background:linear-gradient(100deg,#785b9e,#554d99);}
.block-container {padding-top:2.6rem;padding-bottom:2rem;max-width:1500px;}
.hero {position:relative;overflow:hidden;border-radius:24px;padding:32px 36px;background:linear-gradient(115deg,#25234b,#34305d 65%,#4c3967);border:1px solid #665782;min-height:220px;}
.hero h1 {position:relative;font-size:clamp(32px,4.2vw,60px);line-height:1.1;margin:8px 0 12px;color:#F2F2F7;}
.gradient-text {background:linear-gradient(90deg,#64D9F4,#AAA0FF,#FF9DCD);background-clip:text;-webkit-background-clip:text;color:transparent;}
.eyebrow {font-size:12px;letter-spacing:2px;color:#C8BFFF;font-weight:700;}
.hero p {position:relative;max-width:690px;color:#E0DFF1;font-size:16px;margin:8px 0;}
.hero-wave {position:absolute;right:0;bottom:0;width:46%;height:100%;opacity:.55;pointer-events:none;}
.rule {height:5px;width:65px;border-radius:5px;background:linear-gradient(90deg,#FF9DCD,#AAA0FF);margin:16px 0;}
.glass {border:1px solid #625b86;border-radius:19px;padding:20px;background:linear-gradient(135deg,#37365e,#242447 65%,#49375e);box-shadow:0 8px 24px #10102744;}
.pictogram {min-height:250px;display:flex;align-items:center;gap:22px;flex-wrap:wrap;}
.people {flex:1 1 230px;min-width:0;}
.rate {flex:0 1 190px;border-left:1px solid #777095;padding-left:20px;}
.rate strong {font-size:clamp(28px,4vw,54px);color:#A0FFCA;line-height:1.1;}
.small {font-size:12px;color:#D4D4E6;}
.stat {display:flex;align-items:center;gap:14px;padding:24px 18px;;margin-bottom:10px;border-radius:16px;background:linear-gradient(110deg,#45406b,#302c54);border:1px solid #70638c;}
.stat b {font-size:25px;line-height:1.1;color:#F2F2F7;display:block;}
.stat span {font-size:13px;color:#E0DFF1;}
.symbol {width:36px;height:36px;flex-shrink:0;color:#C7BFFF;}
.info {min-height:225px;}
.info h3,.nav-card h3 {color:#F2F2F7;margin:0 0 10px;font-size:20px;}
.info p,.nav-card p {color:#E0DFF1;font-size:15px;line-height:1.5;}
.card-heading {display:flex;gap:12px;align-items:center;margin-bottom:10px;}
.nav-card {min-height:195px;border-radius:18px;padding:18px;border:1px solid var(--accent);background:linear-gradient(145deg,var(--tint),#292950 72%);}
.nav-card .symbol {color:var(--accent);margin-bottom:10px;}
[data-testid="stPageLink"] a {background:linear-gradient(100deg,#64D9F4,#AAA0FF,#FF9DCD);border-radius:12px;padding:9px 14px;justify-content:center;color:#141438!important;font-weight:700;}
[data-testid="stPageLink"] a p {color:#141438!important;}
.dataset-link {display:inline-block;border:1px solid #C7A6FF;border-radius:20px;padding:7px 16px;color:#F2DFFF!important;text-decoration:none;}
.footer {display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between;}
.footer span {color:#E0DFF1;font-size:13px;}
@media(max-width:700px){.hero{padding:24px}.hero-wave{opacity:.2}.rate{border-left:0;padding-left:0}.info,.nav-card{min-height:0}}
</style>
''', unsafe_allow_html=True)

# Inline vector icons: no external image assets are required.
paths = {
    'people':'<circle cx="12" cy="7" r="3"/><path d="M5 21v-3a7 7 0 0 1 14 0v3M3 10a3 3 0 0 0 0 6M21 10a3 3 0 0 1 0 6"/>',
    'calendar':'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4M17 3v4M3 10h18M8 14h2M14 14h2M8 17h2"/>',
    'globe':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 7h14M5 17h14"/>',
    'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="m12 12 9-9m-5 0h5v5"/>',
    'data':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
    'model':'<rect x="3" y="3" width="18" height="15" rx="2"/><path d="m6 14 4-4 3 2 5-6M8 22h8M12 18v4"/>',
    'bars':'<rect x="3" y="13" width="4" height="8" rx="1"/><rect x="10" y="8" width="4" height="13" rx="1"/><rect x="17" y="3" width="4" height="18" rx="1"/>',
    'network':'<circle cx="12" cy="5" r="3"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/><path d="m10 8-4 8m8-8 4 8M8 19h8"/>',
    'layers':'<path d="m12 3 10 5-10 5L2 8zM2 12l10 5 10-5M2 16l10 5 10-5"/>'
}
def icon(name):
    return f'<svg class="symbol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

def html(content):
    st.markdown(content, unsafe_allow_html=True)

html('''<div class="hero"><svg class="hero-wave" viewBox="0 0 500 260" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="wave" x2="1" y2="1"><stop stop-color="#64D9F4"/><stop offset="1" stop-color="#FF75B5"/></linearGradient></defs><circle cx="410" cy="48" r="105" fill="#AAA0FF" opacity=".15"/><path d="M0 260 Q110 120 230 180 T500 65 V260Z" fill="url(#wave)" opacity=".35"/><path d="M0 260 Q150 180 270 220 T500 130 V260Z" fill="#AAA0FF" opacity=".45"/><g fill="#E5D8FF" opacity=".6"><circle cx="330" cy="65" r="3"/><circle cx="390" cy="115" r="2"/><circle cx="460" cy="30" r="3"/></g></svg><div class="eyebrow">CUNY TECH PREP · DATA SCIENCE</div><h1>Mental Health <span class="gradient-text">in Tech</span></h1><p><b>Understanding Mental Health Treatment-Seeking Behavior</b></p><div class="rule"></div><p>A data-driven exploration of how personal circumstances, workplace culture, and access to mental health resources relate to treatment-seeking in the tech industry.</p></div>''')

# Prefer the portable project path; allow the original local Downloads location.
rate = None
for data_path in [Path(__file__).resolve().parent / 'survey_clean_eda.csv', Path.home() / 'Downloads' / 'survey_clean_eda.csv']:
    if data_path.is_file():
        try:
            survey = pd.read_csv(data_path)
            if 'treatment' in survey and len(survey):
                rate = (survey['treatment'] == 'Yes').mean()
                break
        except (OSError, ValueError):
            continue

people = []
for i in range(50):
    color = ('#A0FFCA' if i < round(rate * 50) else '#FF9DCD') if rate is not None else ['#64D9F4','#AAA0FF','#FF9DCD','#A0FFCA'][i % 4]
    x, y = 15 + (i % 10)*30, 5 + (i // 10)*38
    people.append(f'<g transform="translate({x},{y})" fill="{color}"><circle cy="5" r="4.5"/><rect x="-5" y="11" width="10" height="15" rx="3"/><rect x="-9" y="12" width="3" height="14" rx="1.5"/><rect x="6" y="12" width="3" height="14" rx="1.5"/><rect x="-5" y="23" width="4" height="12" rx="2"/><rect x="1" y="23" width="4" height="12" rx="2"/></g>')
rate_text = f'<strong>{rate:.1%}</strong><p>of respondents reported seeking mental health treatment.</p>' if rate is not None else '<strong>1,259</strong><p>Survey respondents</p><div class="small">Illustrative pictograms</div>'
left, right = st.columns([2, 1], vertical_alignment="center")
with left:
    html(f'<div class="glass pictogram"><div class="people"><svg viewBox="0 0 300 195" width="100%" role="img" aria-label="Survey respondent pictograms">{"".join(people)}</svg></div><div class="rate">{rate_text}</div></div>')
with right:
    for key,value,label in [('people','1,259','Survey Respondents'),('calendar','2014','Survey Year'),('globe','48','Countries Represented')]:
        html(f'<div class="stat">{icon(key)}<div><b>{value}</b><span>{label}</span></div></div>')

left,right = st.columns(2)
with left:
    html(f'<div class="glass info"><div class="card-heading">{icon("target")}<h3>Project Objective</h3></div><p>Identify personal and workplace characteristics associated with mental health treatment-seeking and evaluate how well these characteristics can be used to classify reported treatment-seeking behavior.</p></div>')
with right:
    html(f'<div class="glass info"><div class="card-heading">{icon("data")}<h3>About the Dataset</h3></div><p>The 2014 Mental Health in Tech Survey by Open Sourcing Mental Illness (OSMI) includes demographics, workplace environments, mental health resources, and treatment-seeking experiences.</p><a class="dataset-link" href="https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey" target="_blank" rel="noopener">View Original Dataset ↗</a></div>')

st.header('Explore the Dashboard')
items = [
    ('model','Interactive Model','Explore estimated treatment-seeking probabilities with a short questionnaire.','#A0FFCA','#355a62','1_Interactive_Model.py','Take the Survey →'),
    ('bars','Exploratory Analysis','Explore respondent demographics and treatment-seeking patterns.','#FF9DCD','#69435f','2_Exploratory_Analysis.py','Explore →'),
    ('network','Statistical Analysis','Examine the strength and significance of associations.','#C7BFFF','#50416e','3_Statistical_Analysis.py','Explore →'),
    ('layers','Model Performance','Compare classification algorithms and important features.','#64D9F4','#355777','4_Model_Performance.py','Explore →'),
]
for col,item in zip(st.columns(4),items):
    key,title,description,accent,tint,filename,label = item
    with col:
        html(f'<div class="nav-card" style="--accent:{accent};--tint:{tint}">{icon(key)}<h3>{title}</h3><p>{description}</p></div>')
        # Match either pages/ or Pages/ on local installations.
        folder = next((p for p in ['pages','Pages'] if (Path(__file__).resolve().parent / p / filename).is_file()), 'pages')
        if (Path(__file__).resolve().parent / folder / filename).is_file():
            st.page_link(f'{folder}/{filename}', label=label)
        else:
            st.caption('Page file not found.')

html(f'<div class="glass footer"><div class="card-heading">{icon("people")}<b>Project Contributors</b></div><span>Emma Katz</span><span>Malaak Ghanem</span><span>Mohammad Bahar</span><span>Tony Mapeke</span><span>CUNY Tech Prep · Fall 2026</span></div>')
html('''<svg viewBox="0 0 1200 90" width="100%" aria-hidden="true"><defs><linearGradient id="bottom"><stop stop-color="#64D9F4"/><stop offset=".5" stop-color="#AAA0FF"/><stop offset="1" stop-color="#FF75B5"/></linearGradient></defs><path d="M0 75 Q140 5 300 55 T600 40 T900 35 T1200 15 V90 H0Z" fill="url(#bottom)" opacity=".22"/><path d="M0 90 Q150 35 300 75 T600 60 T900 65 T1200 45 V90Z" fill="#AAA0FF" opacity=".22"/></svg>''')
