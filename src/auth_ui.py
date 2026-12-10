"""Shared presentation and Streamlit session helpers for authentication pages."""

from typing import Callable

import streamlit as st

from src.models import InterviewSession


AUTH_CSS = """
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
body, .stApp, .stApp * { font-family: 'Inter', sans-serif; }
.stApp [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded" !important;
    font-weight: normal; font-style: normal; font-size: 20px; line-height: 1;
    letter-spacing: normal; text-transform: none; white-space: nowrap;
    word-wrap: normal; direction: ltr; -webkit-font-feature-settings: "liga";
    -webkit-font-smoothing: antialiased;
}
.stApp { background: var(--white); color: var(--slate); }
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer,
section[data-testid="stSidebar"] { display: none !important; }
[data-testid="stMain"] { padding-top: 0 !important; }
[data-testid="stMainBlockContainer"] { max-width: none !important; padding: 0 !important; }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }
.stApp [data-testid="stMarkdownContainer"] p { color: var(--slate); }
.st-key-auth-page { min-height: 100vh; padding: 34px 24px; background: linear-gradient(145deg, #EFF6FF 0%, #FFFFFF 68%); }
.st-key-auth-page > [data-testid="stHorizontalBlock"] { max-width: 1040px; min-height: calc(100vh - 68px); margin: 0 auto; align-items: stretch; gap: 28px; }
.auth-story {
    display: flex; min-height: 530px; flex-direction: column; justify-content: space-between;
    padding: 38px; border-radius: 20px; background: var(--blue); color: var(--white);
}
.auth-brand { display: flex; align-items: center; gap: 10px; color: var(--white); font-size: 15px; font-weight: 700; }
.auth-mark { width: 31px; height: 31px; display: grid; place-items: center; border-radius: 9px; background: rgba(255,255,255,.16); }
.auth-mark svg { width: 19px; height: 19px; }
.auth-story-copy { max-width: 390px; padding: 36px 0; }
.auth-kicker { margin-bottom: 12px; color: #DBEAFE; font-size: 11px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
.auth-story h1 { margin: 0 0 15px; color: var(--white); font-size: clamp(31px, 4vw, 43px); line-height: 1.12; letter-spacing: -.04em; }
.auth-story p { margin: 0; color: #EFF6FF !important; font-size: 14px; line-height: 1.75; }
.auth-points { display: grid; gap: 12px; color: #EFF6FF; font-size: 12px; }
.auth-point { display: flex; align-items: center; gap: 10px; }
.auth-check { width: 19px; height: 19px; display: grid; place-items: center; border: 1px solid rgba(255,255,255,.55); border-radius: 50%; font-size: 11px; }
.st-key-auth-card { max-width: 460px; width: 100%; margin: auto; padding: 35px; border: 1px solid var(--border); border-radius: 20px; background: var(--white); box-shadow: 0 12px 40px rgba(29,78,216,.09); }
.auth-card-heading { margin-bottom: 25px; }
.auth-card-heading h2 { margin: 0 0 8px; color: var(--navy); font-size: 28px; line-height: 1.2; letter-spacing: -.03em; }
.auth-card-heading p { margin: 0; color: var(--slate); font-size: 13px; line-height: 1.6; }
.st-key-auth-card label, .st-key-auth-card [data-testid="stMarkdownContainer"] label { color: var(--navy) !important; font-size: 12px; font-weight: 600; }
.st-key-auth-card [data-baseweb="input"] input { min-height: 43px; border-color: var(--border); border-radius: 9px; }
.st-key-auth-card [data-baseweb="input"]:focus-within { border-color: var(--blue); box-shadow: 0 0 0 1px var(--blue); }
.st-key-auth-card [data-testid="stForm"] { border: 0; padding: 0; }
.st-key-auth-card [data-testid="InputInstructions"] { display: none !important; }
.st-key-auth-card [data-testid="stFormSubmitButton"] button {
    min-height: 45px; border: 1px solid var(--blue); border-radius: 10px;
    background: var(--blue); color: var(--white); font-size: 13px; font-weight: 600;
}
.st-key-auth-card [data-testid="stFormSubmitButton"] button * { color: var(--white) !important; }
.st-key-auth-card [data-testid="stFormSubmitButton"] button:hover { border-color: #1E40AF; background: #1E40AF; }
.st-key-auth-card [data-testid="stButton"] button {
    min-height: 43px; border: 1px solid var(--border); border-radius: 10px;
    background: var(--white); color: var(--blue); font-size: 13px; font-weight: 600;
}
.st-key-auth-card [data-testid="stButton"] button * { color: var(--blue) !important; }
.st-key-auth-card [data-testid="stButton"] button:hover { border-color: var(--blue); background: var(--tint); color: var(--blue); }
.auth-divider { display: flex; align-items: center; gap: 12px; margin: 15px 0; color: #64748B; font-size: 11px; }
.auth-divider:before, .auth-divider:after { height: 1px; flex: 1; background: var(--border); content: ''; }
.st-key-auth-footer { margin-top: 20px; padding-top: 16px; border-top: 1px solid var(--border); }
.st-key-auth-footer > [data-testid="stVerticalBlock"] { gap: 5px !important; }
.st-key-auth-footer [data-testid="stHorizontalBlock"] { align-items: center; gap: 6px; }
.st-key-auth-footer [data-testid="stMarkdownContainer"] p { margin: 0; color: var(--slate); font-size: 12px; line-height: 1.5; }
.st-key-auth-footer [data-testid="stPageLink-NavLink"] {
    min-height: 32px; justify-content: flex-start; padding: 0;
    border: 0; border-radius: 6px; background: transparent; box-shadow: none;
}
.st-key-auth-footer [data-testid="stPageLink-NavLink"] p {
    color: var(--blue) !important; font-size: 12px; font-weight: 600;
}
.st-key-auth-footer [data-testid="stPageLink-NavLink"]:hover { background: var(--tint); }
.st-key-auth-home-link [data-testid="stPageLink-NavLink"] {
    min-height: 28px; padding-left: 2px;
}
.st-key-auth-home-link [data-testid="stPageLink-NavLink"] p {
    color: #64748B !important; font-size: 11px; font-weight: 500;
}
.auth-safety { margin-top: 18px; padding-top: 15px; border-top: 1px solid var(--border); color: #64748B; font-size: 10px; line-height: 1.6; }
.auth-error { margin: 10px 0; padding: 10px 12px; border: 1px solid var(--border); border-radius: 9px; background: var(--tint); color: var(--navy); font-size: 12px; line-height: 1.5; }
@media (max-width: 760px) {
    .st-key-auth-page { padding: 20px 16px; }
    .st-key-auth-page > [data-testid="stHorizontalBlock"] { gap: 18px; }
    .auth-story { min-height: 300px; padding: 25px; }
    .auth-story-copy { padding: 25px 0; }
    .auth-points { grid-template-columns: 1fr; }
    .st-key-auth-card { padding: 27px 22px; }
}
</style>
"""


def render_auth_layout(
    title: str,
    description: str,
    render_form: Callable[[], None],
) -> None:
    st.markdown(AUTH_CSS, unsafe_allow_html=True)
    with st.container(key="auth-page"):
        story, form_column = st.columns([1, 1])
        with story:
            st.markdown(
                """
                <section class="auth-story">
                  <div class="auth-brand">
                    <span class="auth-mark"><svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18V6l7 8 7-8v12"/><path d="M5 18h14"/></svg></span>
                    <span>AI Interviewer</span>
                  </div>
                  <div class="auth-story-copy">
                    <div class="auth-kicker">Practice with purpose</div>
                    <h1>Make your next interview feel familiar.</h1>
                    <p>Prepare with your target role and resume, then review a structured scorecard after your practice round.</p>
                  </div>
                  <div class="auth-points">
                    <div class="auth-point"><span class="auth-check">✓</span><span>Six focused questions per session</span></div>
                    <div class="auth-point"><span class="auth-check">✓</span><span>Role-aware practice in text mode</span></div>
                    <div class="auth-point"><span class="auth-check">✓</span><span>Resume and interview data stay in your session</span></div>
                  </div>
                </section>
                """,
                unsafe_allow_html=True,
            )
        with form_column:
            with st.container(key="auth-card"):
                st.markdown(
                    f"""
                    <div class="auth-card-heading">
                      <h2>{title}</h2>
                      <p>{description}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                render_form()


def render_auth_footer(prompt: str, destination: str, link_label: str) -> None:
    with st.container(key="auth-footer"):
        prompt_column, link_column = st.columns([1.55, 0.8])
        with prompt_column:
            st.markdown(f"<p>{prompt}</p>", unsafe_allow_html=True)
        with link_column:
            st.page_link(destination, label=link_label, use_container_width=True)
        with st.container(key="auth-home-link"):
            st.page_link("landing.py", label="Back to home")


def start_demo_session() -> None:
    _clear_interview_state()
    st.session_state["session"] = InterviewSession(
        candidate_name="Demo Candidate",
        target_role="Software Engineer",
        resume_summary={
            "summary": (
                "Synthetic demo profile for a software engineering candidate "
                "with sample Python and API project experience."
            ),
            "skills": ["Python", "APIs", "SQL", "Git"],
            "experience": ["Sample coursework and project-based experience."],
            "education": ["Sample computer science studies."],
            "projects": ["Sample Python API project using SQL."],
            "topics_to_explore": [
                "Python API design",
                "SQL queries",
                "testing",
                "debugging",
            ],
            "unclear_or_missing": [],
        },
        status="interview",
    )
    st.session_state["auth_user"] = {
        "email": "demo@example.test",
        "is_demo": True,
    }
    st.session_state["_auth_redirect_to_dashboard"] = True


def sign_out() -> None:
    _clear_interview_state()
    st.session_state.pop("auth_user", None)
    st.session_state.pop("_auth_redirect_to_dashboard", None)


def _clear_interview_state() -> None:
    for key in ("session", "groq_error", "result"):
        st.session_state.pop(key, None)
    for key in list(st.session_state.keys()):
        if key.startswith("answer_"):
            st.session_state.pop(key, None)
