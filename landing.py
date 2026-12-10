# Run main.py: it makes this page the native default and keeps app.py as Dashboard.

from datetime import datetime

import streamlit as st

from src.auth_ui import sign_out, start_demo_session


st.set_page_config(
    page_title="AI Interviewer | Practice with purpose",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if st.session_state.pop("_auth_redirect_to_dashboard", False):
    if st.session_state.get("auth_user"):
        st.switch_page("app.py")


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --blue: #1D4ED8;
    --navy: #0B1B3F;
    --tint: #EFF6FF;
    --border: #DBEAFE;
    --slate: #475569;
    --white: #FFFFFF;
}

html { scroll-behavior: smooth; scroll-padding-top: 84px; }
body, .stApp, .stApp * { font-family: 'Inter', sans-serif; }
.stApp { background: var(--white); color: var(--slate); }
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer:not(.footer-wrap),
section[data-testid="stSidebar"] { display: none !important; }
[data-testid="stMain"] { padding-top: 0 !important; }
[data-testid="stMainBlockContainer"] { max-width: none !important; padding: 0 !important; }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }
.stApp [data-testid="stMarkdownContainer"] p { color: var(--slate); }
.stApp [data-testid="stHorizontalBlock"] { gap: 24px; }

.st-key-site-header {
    position: sticky;
    top: 0;
    z-index: 1000;
    background: rgba(255,255,255,.97);
    border-bottom: 1px solid var(--border);
    backdrop-filter: blur(12px);
}
.st-key-site-header [data-testid="stHorizontalBlock"] {
    max-width: 1168px;
    margin: 0 auto;
    padding: 13px 24px;
    align-items: center;
    gap: 22px;
}
.brand { display: flex; align-items: center; gap: 10px; white-space: nowrap; color: var(--navy); font-size: 15px; font-weight: 700; }
.brand-mark { width: 30px; height: 30px; display: grid; place-items: center; border-radius: 9px; background: var(--blue); }
.brand-mark svg { width: 19px; height: 19px; }
.site-nav { display: flex; align-items: center; justify-content: flex-end; gap: 27px; white-space: nowrap; }
.site-nav a, .footer-links a { color: var(--slate); text-decoration: none; font-size: 13px; font-weight: 500; transition: color .2s ease; }
.site-nav a:hover, .footer-links a:hover { color: var(--blue); }
.stApp [data-testid="stPageLink-NavLink"] {
    min-height: 42px;
    padding: 0 19px;
    justify-content: center;
    border: 1px solid var(--blue);
    border-radius: 10px;
    background: var(--blue);
    color: var(--white) !important;
    text-decoration: none !important;
    box-shadow: none;
    transition: background .2s ease, transform .2s ease;
}
[data-testid="stPageLink-NavLink"]:hover { background: #1e40af; transform: translateY(-1px); }
[data-testid="stPageLink-NavLink"] p { color: var(--white) !important; font-size: 13px; font-weight: 600; }
.st-key-site-header [data-testid="stPageLink-NavLink"] {
    min-height: 40px; padding: 0 14px; border-color: var(--border);
    background: var(--white); color: var(--navy); box-shadow: none;
}
.st-key-site-header [data-testid="stPageLink-NavLink"] p { color: var(--navy) !important; }
.st-key-site-header [data-testid="stPageLink-NavLink"]:hover { background: var(--tint); }
.st-key-header-actions [data-testid="stHorizontalBlock"] { gap: 8px; }
.st-key-header-actions [data-testid="stButton"] button {
    min-height: 40px; padding: 0 14px; border: 1px solid var(--blue);
    border-radius: 10px; background: var(--blue); color: var(--white);
    font-size: 12px; font-weight: 600;
}
.st-key-header-actions [data-testid="stButton"] button * { color: var(--white) !important; }
.st-key-header-actions [data-testid="stButton"] button:hover { border-color: #1E40AF; background: #1E40AF; }
.st-key-hero-actions [data-testid="stButton"] button {
    min-height: 44px; padding: 0 17px; border: 1px solid var(--border);
    border-radius: 10px; background: var(--white); color: var(--blue);
    font-size: 13px; font-weight: 600;
}
.st-key-hero-actions [data-testid="stButton"] button:hover { border-color: var(--blue); background: var(--tint); }
.st-key-hero-actions [data-testid="stButton"] button * { color: var(--blue) !important; }
.st-key-hero-actions .stMarkdown a {
    display: inline-flex; min-height: 44px; align-items: center; padding: 0 17px;
    border: 1px solid var(--border); border-radius: 10px; color: var(--blue);
    background: var(--white); font-size: 13px; font-weight: 600; text-decoration: none;
}
.st-key-hero-actions .stMarkdown a:hover { border-color: var(--blue); background: var(--tint); }

.st-key-landing-hero {
    background: radial-gradient(ellipse at 78% 16%, #DBEAFE 0%, #EFF6FF 30%, #FFFFFF 76%);
}
.st-key-landing-hero > div {
    max-width: 1168px;
    margin: 0 auto;
    padding: 54px 24px 67px;
}
.st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] {
    display: flex !important; flex-wrap: nowrap !important; align-items: center; gap: 48px;
}
.st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] > [data-testid="column"] {
    min-width: 0; width: auto !important;
}
.st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] > [data-testid="column"]:first-child {
    flex: .94 1 0% !important;
}
.st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] > [data-testid="column"]:last-child {
    flex: 1.06 1 0% !important;
}
.hero-copy { padding: 8px 0; }
.eyebrow {
    display: inline-flex; align-items: center; gap: 8px; padding: 7px 11px;
    border: 1px solid var(--border); border-radius: 999px; background: rgba(255,255,255,.8);
    color: #35527E; font-size: 10px; font-weight: 700; letter-spacing: .07em; text-transform: uppercase;
}
.eyebrow-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--blue); }
.hero-copy h1 { max-width: 520px; margin: 20px 0 17px; color: #111827; font-size: clamp(44px, 5vw, 57px); line-height: .99; letter-spacing: -.055em; font-weight: 700; }
.hero-accent { color: var(--blue); }
.hero-copy .hero-description { max-width: 500px; margin: 0; color: var(--slate); font-size: 15px; line-height: 1.75; }
.hero-footnote { margin: 11px 0 0; color: #94A3B8; font-size: 9px; line-height: 1.5; }
.st-key-hero-actions { margin-top: 22px; }
.st-key-hero-actions [data-testid="stHorizontalBlock"] { gap: 10px; }
.st-key-hero-actions [data-testid="stPageLink-NavLink"] { min-height: 44px; padding: 0 17px; }
.trust-row { display: flex; flex-wrap: wrap; gap: 15px; margin-top: 20px; color: var(--slate); font-size: 11px; font-weight: 500; }
.trust-row span { display: inline-flex; align-items: center; gap: 7px; }
.trust-row svg { width: 15px; height: 15px; color: var(--blue); }

.product-window { position: relative; max-width: 505px; margin: 0 auto 10px; border: 1px solid #D9E3F1; border-radius: 16px; background: var(--white); box-shadow: 0 22px 60px rgba(15,35,70,.15); }
.window-top { display: flex; align-items: center; gap: 6px; height: 40px; padding: 0 15px; border-bottom: 1px solid #E5EBF3; border-radius: 16px 16px 0 0; background: #FAFCFF; }
.window-dot { width: 7px; height: 7px; border-radius: 50%; background: #BFDBFE; }
.window-label { margin-left: 9px; color: #27364B; font-size: 10px; font-weight: 700; }
.window-sample { margin-left: auto; padding: 5px 8px; border: 1px solid var(--border); border-radius: 7px; background: var(--tint); color: var(--blue); font-size: 9px; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; }
.mock-body { padding: 16px 17px 18px; }
.mock-meta { display: flex; justify-content: space-between; align-items: center; margin-bottom: 11px; color: #64748B; font-size: 9px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
.mock-chip { padding: 5px 8px; border: 1px solid var(--border); border-radius: 999px; background: #F8FAFF; color: var(--blue); font-size: 9px; letter-spacing: 0; text-transform: none; }
.mock-participants { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }
.mock-participant { min-height: 125px; display: flex; flex-direction: column; justify-content: center; align-items: center; border-radius: 9px; }
.mock-participant.interviewer { background: #13213A; color: var(--white); }
.mock-participant.candidate { background: linear-gradient(145deg, #D9E4F1, #AEBED2); color: #334A68; }
.mock-avatar { width: 54px; height: 54px; display: grid; place-items: center; overflow: hidden; border: 2px solid rgba(255,255,255,.78); border-radius: 50%; background: #DCEBFF; }
.mock-avatar svg { width: 34px; height: 34px; }
.candidate .mock-avatar { border-color: rgba(255,255,255,.8); background: #F4F7FB; }
.candidate .mock-avatar svg { width: 30px; height: 30px; color: #7185A0; }
.mock-person-name { margin-top: 8px; font-size: 10px; font-weight: 700; }
.mock-person-role { margin-top: 2px; color: #C6D5E9; font-size: 8px; }
.candidate .mock-person-role { color: #536780; }
.mock-question-card { margin-top: 10px; padding: 12px 13px; border: 1px solid #E1E8F1; border-radius: 9px; background: var(--white); }
.mock-question-label { margin-bottom: 6px; color: var(--blue); font-size: 9px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
.mock-question { margin: 0; color: #18243A; font-size: 12px; line-height: 1.5; font-weight: 600; }
.mock-bottom { display: flex; align-items: center; justify-content: space-between; margin-top: 11px; min-height: 24px; }
.mock-live { display: inline-flex; align-items: center; gap: 6px; color: #475569; font-size: 9px; font-weight: 600; }
.mock-live:before { width: 7px; height: 7px; border-radius: 50%; background: #22C55E; content: ''; }
.mock-score-popover { position: static; flex: 0 0 auto; display: flex; align-items: center; gap: 10px; padding: 8px 10px; border: 1px solid #E0E7F0; border-radius: 10px; background: var(--white); box-shadow: 0 6px 16px rgba(15,35,70,.1); }
.mock-score-label { color: #64748B; font-size: 8px; font-weight: 600; }
.mock-score-value { margin-top: 2px; color: #17233B; font-size: 17px; font-weight: 700; }
.sample-caption { max-width: 100%; margin: 8px 2px 0; color: #64748B; font-size: 8px; line-height: 1.4; text-align: right; }

.landing-section { max-width: 1168px; margin: 0 auto; padding: 88px 24px; animation: section-in .65s ease both; }
@keyframes section-in { from { opacity: .75; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
.section-heading { max-width: 650px; margin-bottom: 37px; }
.section-kicker { margin-bottom: 10px; color: var(--blue); font-size: 11px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.section-heading h2, .score-copy h2 { margin: 0 0 12px; color: var(--navy); font-size: clamp(30px, 3.2vw, 39px); line-height: 1.17; letter-spacing: -.035em; font-weight: 700; }
.section-heading p, .score-copy > p { margin: 0; color: var(--slate); font-size: 15px; line-height: 1.7; }

.steps-grid { position: relative; display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.steps-grid:before { position: absolute; z-index: 0; top: 31px; left: 12.5%; right: 12.5%; height: 1px; background: var(--border); content: ''; }
.step-card { position: relative; z-index: 1; min-height: 212px; padding: 22px 19px; border: 1px solid var(--border); border-radius: 16px; background: var(--white); box-shadow: 0 4px 24px rgba(29,78,216,.06); transition: transform .2s ease, box-shadow .2s ease; }
.step-card:hover, .feature-card:hover, .audience-card:hover { transform: translateY(-4px); box-shadow: 0 10px 28px rgba(29,78,216,.11); }
.step-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 24px; }
.step-number { width: 25px; height: 25px; display: grid; place-items: center; border-radius: 50%; background: var(--blue); color: var(--white); font-size: 11px; font-weight: 700; }
.line-icon { width: 23px; height: 23px; color: var(--blue); }
.step-card h3, .feature-card h3 { margin: 0 0 8px; color: var(--navy); font-size: 15px; line-height: 1.4; letter-spacing: -.015em; }
.step-card p, .feature-card p { margin: 0; color: var(--slate); font-size: 12px; line-height: 1.65; }
.section-note { margin: 18px 0 0; color: #64748B; font-size: 12px; line-height: 1.6; }

.features-section { background: var(--tint); }
.features-inner { max-width: 1168px; margin: 0 auto; padding: 88px 24px; }
.feature-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
.feature-card { min-height: 174px; padding: 22px; border: 1px solid var(--border); border-radius: 16px; background: var(--white); box-shadow: 0 4px 24px rgba(29,78,216,.06); transition: transform .2s ease, box-shadow .2s ease; }
.feature-icon { width: 36px; height: 36px; display: grid; place-items: center; margin-bottom: 19px; border-radius: 10px; background: var(--tint); color: var(--blue); }
.feature-icon svg { width: 19px; height: 19px; }

.score-section { display: grid; grid-template-columns: .88fr 1.12fr; align-items: center; gap: 66px; }
.score-copy .section-kicker { margin-bottom: 12px; }
.score-points { display: grid; gap: 15px; margin: 27px 0 0; padding: 0; list-style: none; }
.score-points li { display: flex; align-items: flex-start; gap: 11px; color: var(--slate); font-size: 13px; line-height: 1.65; }
.check-icon { flex: 0 0 20px; width: 20px; height: 20px; display: grid; place-items: center; margin-top: 1px; border-radius: 50%; background: var(--tint); color: var(--blue); }
.check-icon svg { width: 12px; height: 12px; }
.scorecard { padding: 23px; border: 1px solid var(--border); border-radius: 17px; background: var(--white); box-shadow: 0 12px 40px rgba(29,78,216,.09); }
.scorecard-top { display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 17px; border-bottom: 1px solid var(--border); }
.scorecard-top h3 { margin: 0; color: var(--navy); font-size: 15px; }
.sample-tag { padding: 5px 8px; border-radius: 999px; background: var(--tint); color: var(--blue); font-size: 9px; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; }
.overall-row { display: flex; align-items: center; gap: 13px; margin: 17px 0 20px; }
.overall-number { color: var(--blue); font-size: 38px; line-height: 1; font-weight: 700; letter-spacing: -.05em; }
.overall-copy strong { display: block; color: var(--navy); font-size: 12px; }
.overall-copy span { display: block; margin-top: 4px; color: #64748B; font-size: 10px; }
.score-line { margin: 12px 0; }
.score-line-head { display: flex; justify-content: space-between; margin-bottom: 6px; color: var(--slate); font-size: 10px; }
.score-line-head strong { color: var(--navy); font-weight: 600; }
.score-track { height: 5px; overflow: hidden; border-radius: 999px; background: var(--tint); }
.score-fill { height: 100%; border-radius: inherit; background: var(--blue); }
.score-summary { margin-top: 17px; padding: 13px 14px; border-radius: 10px; background: var(--tint); }
.score-summary strong { display: block; margin-bottom: 5px; color: var(--navy); font-size: 10px; }
.score-summary p { margin: 0; color: var(--slate); font-size: 10px; line-height: 1.6; }
.score-disclaimer { margin: 11px 0 0; color: #64748B; font-size: 10px; line-height: 1.55; }

.audience-section { background: #F8FBFF; }
.audience-inner { max-width: 1168px; margin: 0 auto; padding: 67px 24px; }
.audience-inner .section-heading { margin-bottom: 25px; }
.audience-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
.audience-card { padding: 20px 21px; border: 1px solid var(--border); border-radius: 14px; background: var(--white); transition: transform .2s ease, box-shadow .2s ease; }
.audience-card h3 { margin: 0 0 7px; color: var(--navy); font-size: 14px; }
.audience-card p { margin: 0; color: var(--slate); font-size: 12px; line-height: 1.6; }

.faq-list { display: grid; gap: 10px; max-width: 850px; }
.faq-list details { padding: 17px 19px; border: 1px solid var(--border); border-radius: 12px; background: var(--white); }
.faq-list summary { position: relative; padding-right: 28px; color: var(--navy); font-size: 13px; font-weight: 600; cursor: pointer; list-style: none; }
.faq-list summary::-webkit-details-marker { display: none; }
.faq-list summary:after { position: absolute; right: 0; top: -1px; color: var(--blue); font-size: 18px; content: '+'; }
.faq-list details[open] summary:after { content: '-'; }
.faq-list details p { margin: 12px 0 0; color: var(--slate); font-size: 12px; line-height: 1.7; }

.st-key-final-cta { margin-top: 15px; background: var(--blue); }
.st-key-final-cta > div { max-width: 1168px; margin: 0 auto; padding: 43px 24px; }
.st-key-final-cta [data-testid="stHorizontalBlock"] { align-items: center; gap: 30px; }
.cta-copy h2 { margin: 0 0 8px; color: var(--white); font-size: 27px; line-height: 1.2; letter-spacing: -.03em; }
.cta-copy p { margin: 0; color: #DBEAFE !important; font-size: 13px; line-height: 1.65; }
.st-key-final-cta [data-testid="stPageLink-NavLink"] { min-height: 45px; border-color: var(--white); background: var(--white); }
.st-key-final-cta [data-testid="stPageLink-NavLink"]:hover { background: var(--tint); }
.st-key-final-cta [data-testid="stPageLink-NavLink"] p { color: var(--blue) !important; }

.footer-wrap { max-width: 1168px; margin: 0 auto; padding: 31px 24px 35px; }
.footer-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 24px; padding-bottom: 25px; border-bottom: 1px solid var(--border); }
.footer-description { max-width: 380px; margin: 11px 0 0; color: var(--slate); font-size: 11px; line-height: 1.65; }
.footer-links { display: flex; flex-wrap: wrap; gap: 20px; padding-top: 8px; }
.footer-bottom { display: flex; justify-content: space-between; gap: 16px; padding-top: 17px; color: #64748B; font-size: 10px; }

@media (max-width: 760px) {
    .st-key-site-header [data-testid="stHorizontalBlock"] { padding: 11px 17px; gap: 10px; }
    .st-key-site-header [data-testid="stHorizontalBlock"] > div:nth-child(2) { display: none; }
    .st-key-site-header [data-testid="stHorizontalBlock"] > div:first-child { flex: 1; }
    .st-key-site-header [data-testid="stHorizontalBlock"] > div:last-child { flex: 0 0 auto; }
    .st-key-site-header [data-testid="stPageLink-NavLink"] { padding: 0 13px; }
    .st-key-landing-hero > div { padding: 48px 20px 54px; }
    .st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] { gap: 28px; }
    .hero-copy h1 { font-size: clamp(39px, 10vw, 52px); }
    .hero-copy .hero-description { font-size: 15px; }
    .product-window { max-width: 100%; transform: none; }
    .landing-section, .features-inner { padding: 65px 20px; }
    .steps-grid { grid-template-columns: repeat(2, 1fr); }
    .steps-grid:before { display: none; }
    .feature-grid { grid-template-columns: repeat(2, 1fr); }
    .score-section { grid-template-columns: 1fr; gap: 31px; }
    .audience-inner { padding: 57px 20px; }
    .audience-grid { grid-template-columns: 1fr; }
    .st-key-final-cta > div { padding: 36px 20px; }
    .footer-wrap { padding: 27px 20px; }
}
@media (max-width: 600px) {
    .st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; }
    .st-key-landing-hero > [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] > [data-testid="column"] {
        flex: 1 1 100% !important; width: 100% !important;
    }
}
@media (max-width: 480px) {
    .stApp [data-testid="stHorizontalBlock"] { gap: 12px; }
    .brand { font-size: 13px; }
    .brand-mark { width: 28px; height: 28px; }
    .st-key-site-header [data-testid="stPageLink-NavLink"] { min-height: 40px; padding: 0 10px; }
    .st-key-site-header [data-testid="stPageLink-NavLink"] p { font-size: 11px; }
    .hero-copy h1 { font-size: 40px; }
    .st-key-hero-actions [data-testid="stHorizontalBlock"] { gap: 8px; }
    .st-key-hero-actions [data-testid="stPageLink-NavLink"], .st-key-hero-actions .stMarkdown a,
    .st-key-hero-actions [data-testid="stButton"] button { min-height: 43px; padding: 0 12px; font-size: 11px; }
    .trust-row { gap: 10px 14px; font-size: 10px; }
    .mock-body { padding: 19px 16px; }
    .steps-grid, .feature-grid { grid-template-columns: 1fr; }
    .step-card { min-height: auto; }
    .feature-card { min-height: auto; }
    .footer-top, .footer-bottom { flex-direction: column; }
}
</style>
"""


def render_header() -> None:
    with st.container(key="site-header"):
        brand, nav, action = st.columns([1.1, 2.5, 1.55])
        with brand:
            st.markdown(
                """
                <div class="brand">
                  <span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18V6l7 8 7-8v12"/><path d="M5 18h14"/></svg></span>
                  <span>AI Interviewer</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with nav:
            st.markdown(
                """
                <nav class="site-nav" aria-label="Main navigation">
                  <a href="#home">Home</a>
                  <a href="#how-it-works">How it works</a>
                  <a href="#features">Features</a>
                  <a href="#why-ai-interviewer">Why AI Interviewer</a>
                </nav>
                """,
                unsafe_allow_html=True,
            )
        with action:
            with st.container(key="header-actions"):
                if st.session_state.get("auth_user"):
                    dashboard, logout = st.columns([1.2, 0.9])
                    with dashboard:
                        st.page_link("app.py", label="Dashboard", use_container_width=True)
                    with logout:
                        st.button(
                            "Sign out",
                            key="landing_sign_out",
                            use_container_width=True,
                            on_click=sign_out,
                        )
                else:
                    login, demo = st.columns([0.75, 1])
                    with login:
                        st.page_link("login.py", label="Log in", use_container_width=True)
                    with demo:
                        st.button(
                            "Try Demo",
                            key="landing_header_try_demo",
                            use_container_width=True,
                            on_click=start_demo_session,
                        )


def render_hero() -> None:
    with st.container(key="landing-hero"):
        left, right = st.columns([0.94, 1.06])
        with left:
            st.markdown(
                """
                <div class="hero-copy" id="home">
                  <span class="eyebrow"><span class="eyebrow-dot"></span>AI-powered mock interviews</span>
                  <h1>Your Next Opportunity Starts With <span class="hero-accent">One Interview.</span></h1>
                  <p class="hero-description">Practise smarter with a text-first mock interview tailored to your target role and resume. Answer six role-aware questions, then review your overall score and clear feedback on what to improve.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            with st.container(key="hero-actions"):
                if st.session_state.get("auth_user"):
                    primary, secondary = st.columns([1.2, 0.9])
                    with primary:
                        st.page_link("app.py", label="Go to dashboard", use_container_width=True)
                    with secondary:
                        st.markdown('<a href="#how-it-works">See how it works</a>', unsafe_allow_html=True)
                else:
                    create, demo = st.columns([1.12, 0.9])
                    with create:
                        st.page_link(
                            "signup.py",
                            label="Create Your Account",
                            use_container_width=True,
                        )
                    with demo:
                        st.button(
                            "Try Demo",
                            key="landing_try_demo",
                            use_container_width=True,
                            on_click=start_demo_session,
                        )
            st.markdown(
                """
                <div class="trust-row">
                  <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>Six questions</span>
                  <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v12H7l-3 3z"/><path d="M8 9h8M8 13h5"/></svg>Text interview</span>
                  <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 4 4L19 6"/></svg>Clear feedback</span>
                </div>
                <p class="hero-footnote">For practice only. Scores are learning feedback, not hiring decisions.</p>
                """,
                unsafe_allow_html=True,
            )
        with right:
            st.markdown(
                """
                <div class="product-window" aria-label="Sample interview screen">
                  <div class="window-top">
                    <span class="window-dot"></span><span class="window-dot"></span><span class="window-dot"></span>
                    <span class="window-label">AI Interview Session</span>
                    <span class="window-sample">Sample</span>
                  </div>
                  <div class="mock-body">
                    <div class="mock-meta"><span>Question 2 of 6</span><span class="mock-chip">Text mode</span></div>
                    <div class="mock-participants">
                      <div class="mock-participant interviewer">
                        <div class="mock-avatar">
                          <svg viewBox="0 0 32 32" fill="none" aria-hidden="true">
                            <circle cx="16" cy="16" r="15" fill="#DCEBFF"/>
                            <path d="M7 29c1-5 4-7 9-7s8 2 9 7" fill="#1D4ED8"/>
                            <circle cx="16" cy="13" r="7" fill="#FFFFFF"/>
                            <path d="M9 12c.5-5 3-7 7-7s6.5 2 7 7c-2-1-3-2-4-4-2 2-5 4-10 4z" fill="#0B1B3F"/>
                            <circle cx="13.5" cy="14" r=".8" fill="#0B1B3F"/><circle cx="18.5" cy="14" r=".8" fill="#0B1B3F"/>
                          </svg>
                        </div>
                        <span class="mock-person-name">Melo</span>
                        <span class="mock-person-role">AI interviewer</span>
                      </div>
                      <div class="mock-participant candidate">
                        <div class="mock-avatar">
                          <svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true">
                            <circle cx="16" cy="11" r="6"/>
                            <path d="M5 30c.5-7 4.5-11 11-11s10.5 4 11 11z"/>
                          </svg>
                        </div>
                        <span class="mock-person-name">You</span>
                        <span class="mock-person-role">Candidate</span>
                      </div>
                    </div>
                    <div class="mock-question-card">
                      <div class="mock-question-label">Melo asks · Question 2</div>
                      <p class="mock-question">Tell me about a project you worked on and the outcome you achieved.</p>
                    </div>
                    <div class="mock-bottom">
                      <span class="mock-live">Sample text session</span>
                      <div class="mock-score-popover">
                        <div><div class="mock-score-label">Sample overall score</div><div class="mock-score-value">78/100</div></div>
                      </div>
                    </div>
                  </div>
                </div>
                <div class="sample-caption">Illustrative interface and sample score.</div>
                """,
                unsafe_allow_html=True,
            )


def render_how_it_works() -> None:
    st.markdown(
        """
        <section class="landing-section" id="how-it-works">
          <div class="section-heading">
            <div class="section-kicker">A simple practice loop</div>
            <h2>From resume to a more confident answer.</h2>
            <p>Four steps take you from a job goal to useful, structured interview practice.</p>
          </div>
          <div class="steps-grid">
            <article class="step-card"><div class="step-top"><span class="step-number">1</span><svg class="line-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M5 21v-2a7 7 0 0 1 14 0v2"/></svg></div><h3>Set your target</h3><p>Enter your name and the job role you want to practise for.</p></article>
            <article class="step-card"><div class="step-top"><span class="step-number">2</span><svg class="line-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/></svg></div><h3>Add your resume</h3><p>Upload a text-readable PDF so questions can use your experience as context.</p></article>
            <article class="step-card"><div class="step-top"><span class="step-number">3</span><svg class="line-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v12H7l-3 3z"/><path d="M8 9h8M8 13h5"/></svg></div><h3>Practise six questions</h3><p>Answer role-aware questions in text, one at a time, at your own pace.</p></article>
            <article class="step-card"><div class="step-top"><span class="step-number">4</span><svg class="line-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19V5M4 19h17"/><path d="m7 15 4-4 3 2 6-7"/></svg></div><h3>Review your results</h3><p>See your overall practice score, scored dimensions, strengths and improvements.</p></article>
          </div>
          <p class="section-note">The current app is text-first. Video/avatar interviewing is not available in this prototype yet.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_features() -> None:
    st.markdown(
        """
        <section class="features-section" id="features">
          <div class="features-inner">
            <div class="section-heading">
              <div class="section-kicker">Made for deliberate practice</div>
              <h2>Useful feedback, grounded in your interview.</h2>
              <p>Bring your own goal and experience. The current version keeps the focus on practice, not hiring decisions.</p>
            </div>
            <div class="feature-grid">
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></svg></div><h3>Role-specific questions</h3><p>Questions are generated around the role you enter and the experience in your resume summary.</p></article>
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h10l4 4v14H5z"/><path d="M15 3v5h5M8 13h8M8 17h6"/></svg></div><h3>Resume in context</h3><p>Upload a text-readable PDF and review its extracted skills, projects and topics before you begin.</p></article>
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v12H7l-3 3z"/><path d="M8 9h8M8 13h5"/></svg></div><h3>Text-first practice</h3><p>Work through one written answer at a time. Video/avatar mode is not active in this version.</p></article>
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19V5M4 19h17"/><path d="m7 15 4-4 3 2 6-7"/></svg></div><h3>Five scoring dimensions</h3><p>Review relevance, role knowledge, clarity, examples and problem solving in one scorecard.</p></article>
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 2.2 5.8L20 11l-5.8 2.2L12 19l-2.2-5.8L4 11l5.8-2.2z"/><path d="m19 15 1.1 2.9L23 19l-2.9 1.1L19 23l-1.1-2.9L15 19l2.9-1.1z"/></svg></div><h3>Actionable review</h3><p>Get a concise feedback summary with strengths and improvement points based on your answers.</p></article>
              <article class="feature-card"><div class="feature-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16M7 4v6M17 4v6M5 12h14v8H5z"/><path d="m9 16 2 2 4-4"/></svg></div><h3>Session controls</h3><p>Clear the current session to remove its resume text and interview answers from session state.</p></article>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_scorecard() -> None:
    st.markdown(
        """
        <section class="landing-section" id="scorecard">
          <div class="score-section" id="why-ai-interviewer">
            <div class="score-copy">
              <div class="section-kicker">The result</div>
              <h2>A scorecard that shows where to focus.</h2>
              <p>Review the overall practice score alongside the areas that shape it. The feedback is a learning aid, not a measure of employability.</p>
              <ul class="score-points">
                <li><span class="check-icon"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 8 3 3 7-7"/></svg></span><span>See how your answers scored across five interview dimensions.</span></li>
                <li><span class="check-icon"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 8 3 3 7-7"/></svg></span><span>Read an overall feedback summary, with strengths and areas to improve.</span></li>
                <li><span class="check-icon"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 8 3 3 7-7"/></svg></span><span>Use resume topics to explore and improvement points to plan another practice round.</span></li>
              </ul>
            </div>
            <div class="scorecard">
              <div class="scorecard-top"><h3>Interview results</h3><span class="sample-tag">Sample</span></div>
              <div class="overall-row"><div class="overall-number">78</div><div class="overall-copy"><strong>Overall practice score</strong><span>Weighted across assessed dimensions</span></div></div>
              <div class="score-line"><div class="score-line-head"><span>Relevance</span><strong>84%</strong></div><div class="score-track"><div class="score-fill" style="width:84%"></div></div></div>
              <div class="score-line"><div class="score-line-head"><span>Role knowledge</span><strong>76%</strong></div><div class="score-track"><div class="score-fill" style="width:76%"></div></div></div>
              <div class="score-line"><div class="score-line-head"><span>Clarity</span><strong>81%</strong></div><div class="score-track"><div class="score-fill" style="width:81%"></div></div></div>
              <div class="score-line"><div class="score-line-head"><span>Examples</span><strong>69%</strong></div><div class="score-track"><div class="score-fill" style="width:69%"></div></div></div>
              <div class="score-line"><div class="score-line-head"><span>Problem solving</span><strong>73%</strong></div><div class="score-track"><div class="score-fill" style="width:73%"></div></div></div>
              <div class="score-summary"><strong>Feedback summary</strong><p>Your examples connect well to the role. For your next round, make your individual contribution and the outcome more explicit.</p></div>
              <p class="score-disclaimer">Illustrative values and feedback. The app does not currently return per-answer comments, a skill-gap list or a project recommendation.</p>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_audience() -> None:
    st.markdown(
        """
        <section class="audience-section">
          <div class="audience-inner">
            <div class="section-heading">
              <div class="section-kicker">A place to start</div>
              <h2>Practice for the step you're taking next.</h2>
            </div>
            <div class="audience-grid">
              <article class="audience-card"><h3>Final-year students</h3><p>Turn project work, coursework and internships into clear interview examples.</p></article>
              <article class="audience-card"><h3>First-job seekers</h3><p>Build a steady answer structure before your first round of applications.</p></article>
              <article class="audience-card"><h3>Career switchers</h3><p>Practise connecting your existing experience to the role you want next.</p></article>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_faq() -> None:
    st.markdown(
        """
        <section class="landing-section" id="faq">
          <div class="section-heading">
            <div class="section-kicker">Frequently asked</div>
            <h2>Good to know before you begin.</h2>
          </div>
          <div class="faq-list">
            <details><summary>How long is the interview?</summary><p>The app asks six questions by default and does not enforce a five-minute timer. The question count can be configured by the project owner.</p></details>
            <details><summary>Can I use text instead of video?</summary><p>Yes. Text is the available interview mode. Video/avatar mode is not operational in this prototype yet.</p></details>
            <details><summary>Is my resume stored?</summary><p>The app keeps extracted resume text in the current Streamlit session, not a database. When Groq is configured, resume text is sent there for analysis. Use &quot;Clear session data&quot; to reset the active interview session.</p></details>
            <details><summary>What job roles can I choose?</summary><p>Enter any target role as text, up to 100 characters. Questions are generated using that role and the resume summary.</p></details>
            <details><summary>How is my score calculated?</summary><p>The score weights relevance (30%), role knowledge (25%), clarity (20%), examples (15%) and problem solving (10%). Dimensions marked unassessed are excluded and the remaining weights are normalized.</p></details>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_final_cta() -> None:
    with st.container(key="final-cta"):
        copy, action = st.columns([2.4, 1])
        with copy:
            st.markdown(
                """
                <div class="cta-copy">
                  <h2>Ready for your first mock interview?</h2>
                  <p>Bring a resume, choose a role and make your next practice round count.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with action:
            if st.session_state.get("auth_user"):
                st.page_link("app.py", label="Go to dashboard", use_container_width=True)
            else:
                st.page_link(
                    "signup.py",
                    label="Create your account",
                    use_container_width=True,
                )


def render_footer() -> None:
    st.markdown(
        f"""
        <footer class="footer-wrap">
          <div class="footer-top">
            <div>
              <div class="brand"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18V6l7 8 7-8v12"/><path d="M5 18h14"/></svg></span><span>AI Interviewer</span></div>
              <p class="footer-description">A focused space to practise interview answers with your resume and target role in mind.</p>
            </div>
            <nav class="footer-links" aria-label="Footer navigation">
              <a href="#how-it-works">How it works</a><a href="#features">Features</a><a href="#scorecard">Scorecard</a><a href="#faq">FAQ</a>
            </nav>
          </div>
          <div class="footer-bottom"><span>Built as a final year project</span><span>Copyright {datetime.now().year} AI Interviewer</span></div>
        </footer>
        """,
        unsafe_allow_html=True,
    )


def render_landing_page() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
    render_header()
    render_hero()
    render_how_it_works()
    render_features()
    render_scorecard()
    render_audience()
    render_faq()
    render_final_cta()
    render_footer()


render_landing_page()
