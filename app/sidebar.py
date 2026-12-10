import streamlit as st


def style_sidebar():
    """Decorate Streamlit's existing multipage navigation."""
    st.markdown('''
<style>
[data-testid="stSidebar"] {
    background: radial-gradient(ellipse at 0% 90%, #354a70 0%, transparent 45%),
                linear-gradient(160deg, #30274e, #171733 75%) !important;
    border-right: 1px solid #51466e;
}
[data-testid="stSidebarNav"]::before {
    content: "MENTAL HEALTH\\A IN TECH";
    white-space: pre;
    display: block;
    font-size: 23px;
    font-weight: 800;
    line-height: 1.25;
    color: #d8b8ff;
    padding: 18px 16px 22px;
    border-bottom: 1px solid #51466e;
    margin-bottom: 18px;
}
[data-testid="stSidebarNav"] ul::before {
    content: "NAVIGATION";
    display: block;
    color: #b9acd9;
    font-size: 11px;
    letter-spacing: 2px;
    padding: 8px 14px;
}
[data-testid="stSidebarNav"] a {
    border-radius: 12px;
    padding: 12px 10px;
    margin: 4px 0;
    transition: background .2s ease;
}
[data-testid="stSidebarNav"] a:hover { background: #454064 !important; }
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: linear-gradient(110deg, #805d9f, #514b96) !important;
    color: white !important;
}
[data-testid="stSidebarNav"] a::before {
    display: inline-block;
    width: 24px;
    flex-shrink: 0;
    color: #c5b1ff;
    font-size: 20px;
    text-align: center;
    margin-right: 7px;
}
[data-testid="stSidebarNav"] li:nth-child(1) a::before { content: "⌂"; }
[data-testid="stSidebarNav"] li:nth-child(2) a::before { content: "▤"; }
[data-testid="stSidebarNav"] li:nth-child(3) a::before { content: "▥"; }
[data-testid="stSidebarNav"] li:nth-child(4) a::before { content: "◇"; }
[data-testid="stSidebarNav"] li:nth-child(5) a::before { content: "▱"; }
[data-testid="stSidebarNav"]::after {
    content: "CUNY Tech Prep\\A Data Science · Fall 2026";
    white-space: pre;
    display: block;
    text-align: center;
    line-height: 1.8;
    font-size: 12px;
    color: #d4c9ef;
    margin: 40px 12px 12px;
    padding: 85px 4px 18px;
    border-radius: 16px;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 270 100'%3E%3Cpath d='M0 45 Q60 0 130 45 T270 20 V100 H0Z' fill='%2364D9F4' opacity='.22'/%3E%3Cpath d='M0 80 Q75 20 150 65 T270 45 V100 H0Z' fill='%23AAA0FF' opacity='.28'/%3E%3C/svg%3E") top center / 100% 90px no-repeat;
}
</style>
''', unsafe_allow_html=True)
