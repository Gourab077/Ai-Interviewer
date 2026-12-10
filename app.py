import html
import json
import time

import streamlit as st
import streamlit.components.v1 as components
from src.config import SETTINGS
from src.models import InterviewSession, InterviewTurn
from src.pdf_service import PDFValidationError, extract_pdf_text, validate_pdf
from src.groq_service import GroqService, GroqServiceError
from src.interview_service import (
    fallback_analysis,
    fallback_question,
    fallback_evaluation,
    overall_score,
)
from src.beyond_presence import avatar_status, managed_agent_url
from src.auth_ui import sign_out

st.set_page_config(
    page_title="AI Interviewer",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if not st.session_state.get("auth_user"):
    st.error("Please launch the app through main.py and sign in or choose Try Demo.")
    st.stop()
st.session_state.pop("_auth_redirect_to_dashboard", None)

st.markdown("""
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
html, body, .stApp, .stApp * { font-family: 'Inter', sans-serif; }
.stApp [data-testid="stFileUploader"] [data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded" !important;
    font-weight: normal; font-style: normal; font-size: 20px; line-height: 1;
    letter-spacing: normal; text-transform: none; white-space: nowrap;
    word-wrap: normal; direction: ltr; -webkit-font-feature-settings: "liga";
    -webkit-font-smoothing: antialiased;
}
.stApp { background: #F5F8FE; color: var(--slate); }
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer,
section[data-testid="stSidebar"] { display: none !important; }
[data-testid="stMain"] { padding-top: 0 !important; }
[data-testid="stMainBlockContainer"] { max-width: none !important; padding: 0 !important; }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }
.stApp [data-testid="stMarkdownContainer"] p { color: var(--slate); }
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: var(--navy); letter-spacing: -.025em; }
.stApp [data-testid="stHorizontalBlock"] { gap: 20px; }

.st-key-dashboard-topbar {
    position: sticky; top: 0; z-index: 1000;
    background: rgba(255,255,255,.97); border-bottom: 1px solid var(--border);
    backdrop-filter: blur(12px);
}
.st-key-dashboard-topbar [data-testid="stHorizontalBlock"] {
    max-width: 1168px; margin: 0 auto; padding: 12px 24px;
    align-items: center; gap: 18px;
}
.dashboard-brand { display: flex; align-items: center; gap: 10px; white-space: nowrap; color: var(--navy); font-size: 14px; font-weight: 700; }
.dashboard-brand-mark { width: 30px; height: 30px; display: grid; place-items: center; border-radius: 9px; background: var(--blue); }
.dashboard-brand-mark svg { width: 18px; height: 18px; }
.topbar-context { color: var(--slate); font-size: 11px; line-height: 1.5; }
.topbar-context strong { display: block; color: var(--navy); font-size: 12px; font-weight: 600; }
.account-identity { display: flex; align-items: center; gap: 8px; overflow: hidden; color: var(--slate); font-size: 11px; white-space: nowrap; }
.account-identity svg { width: 16px; height: 16px; flex: 0 0 16px; color: var(--blue); }
.account-identity span { overflow: hidden; text-overflow: ellipsis; }
.st-key-dashboard-topbar [data-testid="stButton"] button {
    min-height: 38px; padding: 0 12px; border: 1px solid var(--blue);
    border-radius: 9px; background: var(--blue); color: var(--white);
    font-size: 11px; font-weight: 600;
}
.st-key-dashboard-topbar [data-testid="stButton"] button:hover { border-color: #1E40AF; background: #1E40AF; color: var(--white); }

.dashboard-intro { max-width: 1120px; margin: 0 auto; padding: 34px 24px 24px; }
.dashboard-kicker { margin-bottom: 8px; color: var(--blue); font-size: 10px; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
.dashboard-intro h1 { margin: 0 0 8px; color: var(--navy); font-size: clamp(26px, 3vw, 34px); line-height: 1.18; letter-spacing: -.04em; }
.dashboard-intro p { margin: 0; color: var(--slate); font-size: 13px; line-height: 1.65; }
.st-key-candidate-details-card, .st-key-candidate-expectations-card,
.st-key-workflow-card, .st-key-mode-text-card, .st-key-mode-video-card,
.st-key-results-card {
    padding: 26px; border: 1px solid var(--border); border-radius: 16px;
    background: var(--white); box-shadow: 0 4px 24px rgba(29,78,216,.07);
}
.st-key-candidate-details-card, .st-key-candidate-expectations-card { min-height: 100%; }
.st-key-candidate-details-card {
    min-height: 0; padding: 20px 22px;
}
.st-key-candidate-details-card > [data-testid="stVerticalBlock"] { gap: 9px !important; }
.st-key-candidate-details-card [data-testid="InputInstructions"] { display: none !important; }
.st-key-candidate-details-card h3 { margin-bottom: 0; font-size: 19px; }
.st-key-workflow-card, .st-key-results-card { max-width: 1000px; margin: 0 auto 28px; }
.st-key-mode-text-card, .st-key-mode-video-card { height: 100%; }
.st-key-candidate-details-card [data-testid="stVerticalBlock"],
.st-key-candidate-expectations-card [data-testid="stVerticalBlock"],
.st-key-workflow-card [data-testid="stVerticalBlock"],
.st-key-mode-text-card [data-testid="stVerticalBlock"],
.st-key-mode-video-card [data-testid="stVerticalBlock"],
.st-key-results-card [data-testid="stVerticalBlock"] { gap: 14px; }

.stApp label, .stApp [data-testid="stMarkdownContainer"] label { color: var(--navy) !important; font-size: 12px; font-weight: 600; }
.stApp input, .stApp textarea, .stApp [data-baseweb="input"] input,
.stApp [data-baseweb="textarea"] textarea {
    background: var(--white) !important; color: var(--navy) !important;
    caret-color: var(--navy) !important; border-color: var(--border) !important;
    border-radius: 9px !important;
}
.stApp input::placeholder, .stApp textarea::placeholder { color: #64748B !important; opacity: 1; }
.stApp textarea:focus, .stApp input:focus,
.stApp [data-baseweb="textarea"]:focus-within,
.stApp [data-baseweb="input"]:focus-within {
    border-color: var(--blue) !important; box-shadow: 0 0 0 1px var(--blue) !important;
}
.stApp [data-testid="stButton"] button,
.stApp [data-testid="stFormSubmitButton"] button {
    min-height: 42px; border: 1px solid var(--blue); border-radius: 10px;
    background: var(--blue); color: var(--white); font-size: 12px; font-weight: 600;
    transition: background .2s ease, transform .2s ease;
}
.stApp [data-testid="stButton"] button *,
.stApp [data-testid="stFormSubmitButton"] button * { color: inherit !important; }
.stApp [data-testid="stButton"] button:hover,
.stApp [data-testid="stFormSubmitButton"] button:hover {
    border-color: #1E40AF; background: #1E40AF; color: var(--white); transform: translateY(-1px);
}
.stApp [data-testid="stProgressBar"] > div > div { background: var(--blue) !important; }
.stApp [data-testid="stMetric"] { padding: 15px; border: 1px solid var(--border); border-radius: 12px; background: var(--tint); }
.stApp [data-testid="stMetricLabel"] { color: var(--slate) !important; }
.stApp [data-testid="stMetricValue"] { color: var(--navy) !important; }

.st-key-interview-chat {
    max-width: 760px; margin: 8px auto 28px; overflow: hidden;
    border: 1px solid var(--border); border-radius: 18px;
    background: var(--white); box-shadow: 0 12px 36px rgba(29,78,216,.09);
}
.st-key-interview-chat > [data-testid="stVerticalBlock"] {
    display: flex; flex-direction: column; gap: 0 !important;
    height: min(720px, calc(100vh - 150px)); min-height: 430px;
}
.st-key-chat-header, .st-key-chat-context, .st-key-chat-composer { flex: 0 0 auto; }
.st-key-chat-header { padding: 15px 20px; border-bottom: 1px solid #E8EEF8; background: var(--white); }
.st-key-chat-header [data-testid="stHorizontalBlock"] { align-items: center; }
.chat-profile { display: flex; align-items: center; gap: 10px; }
.chat-profile .melo-avatar { width: 36px; height: 36px; flex-basis: 36px; }
.chat-profile-copy strong { display: block; color: var(--navy); font-size: 13px; font-weight: 700; }
.chat-profile-copy small { display: block; margin-top: 2px; color: #64748B; font-size: 9px; font-weight: 700; letter-spacing: .08em; }
.chat-progress-pill, .chat-context-pill {
    display: inline-flex; align-items: center; gap: 7px; padding: 7px 10px;
    border: 1px solid var(--border); border-radius: 999px;
    background: #F8FAFF; color: #334A70; font-size: 10px; font-weight: 600;
}
.chat-progress-pill { float: right; }
.chat-progress-pill svg, .chat-context-pill svg { width: 13px; height: 13px; color: var(--blue); }
.st-key-chat-context { padding: 17px 20px 12px; }
.chat-context-copy { margin: 0 0 10px; color: var(--slate); font-size: 12px; line-height: 1.65; }
.st-key-chat-transcript {
    flex: 1 1 auto; min-height: 0; overflow-y: auto;
    padding: 0 20px 15px; scroll-behavior: smooth;
}
.st-key-chat-transcript > [data-testid="stVerticalBlock"] { gap: 0 !important; }
.st-key-chat-composer { padding: 13px 16px 15px; border-top: 1px solid #E8EEF8; background: #FCFDFF; }
.st-key-chat-composer [data-testid="stHorizontalBlock"] { align-items: flex-end; gap: 10px; }
.st-key-chat-composer textarea { min-height: 72px; }
.st-key-chat-composer [data-testid="stFormSubmitButton"] button {
    min-width: 92px; min-height: 44px; margin-bottom: 1px;
}
.st-key-chat-composer [data-testid="stCaptionContainer"] { margin-top: 5px; }
.chat-row { display: flex; align-items: flex-start; gap: 10px; margin: 16px 0; }
.chat-row.user { justify-content: flex-end; }
.melo-avatar, .candidate-avatar {
    width: 38px; height: 38px; flex: 0 0 38px; overflow: hidden;
    border: 1px solid var(--border); border-radius: 50%; background: var(--tint);
}
.melo-avatar svg { display: block; width: 100%; height: 100%; }
.candidate-avatar { display: grid; place-items: center; background: var(--blue); color: var(--white); font-size: 13px; font-weight: 700; }
.chat-content { max-width: min(720px, 82%); }
.chat-name { display: block; margin: 1px 0 5px; color: var(--navy); font-size: 10px; font-weight: 700; }
.chat-bubble { padding: 13px 15px; border: 1px solid var(--border); border-radius: 4px 14px 14px 14px; background: var(--white); color: var(--slate); font-size: 13px; line-height: 1.7; overflow-wrap: anywhere; }
.user .chat-bubble { border-color: var(--blue); border-radius: 14px 4px 14px 14px; background: var(--blue); color: var(--white); }
.typing-line { display: flex; align-items: center; gap: 9px; color: var(--slate); font-size: 11px; }
.typing-dots { display: inline-flex; gap: 3px; }
.typing-dots i { width: 5px; height: 5px; display: block; border-radius: 50%; background: var(--blue); animation: typing-pulse 1s infinite ease-in-out; }
.typing-dots i:nth-child(2) { animation-delay: .15s; }
.typing-dots i:nth-child(3) { animation-delay: .3s; }
@keyframes typing-pulse { 0%, 60%, 100% { opacity: .35; transform: translateY(0); } 30% { opacity: 1; transform: translateY(-3px); } }
.score { font-size: 58px; font-weight: 800; color: var(--blue); line-height: 1; }
@media (max-width: 760px) {
    .st-key-dashboard-topbar [data-testid="stHorizontalBlock"] { padding: 10px 16px; gap: 10px; }
    .dashboard-intro { padding: 27px 18px 20px; }
    .st-key-candidate-details-card, .st-key-candidate-expectations-card,
    .st-key-workflow-card, .st-key-mode-text-card, .st-key-mode-video-card,
    .st-key-results-card { padding: 21px; }
    .st-key-interview-chat { margin: 6px 12px 20px; }
    .st-key-interview-chat > [data-testid="stVerticalBlock"] { height: min(720px, calc(100vh - 125px)); min-height: 390px; }
    .st-key-chat-header { padding: 13px 14px; }
    .st-key-chat-context { padding: 14px 14px 9px; }
    .st-key-chat-transcript { padding: 0 14px 12px; }
    .st-key-chat-composer { padding: 11px 12px 13px; }
    .chat-content { max-width: 82%; }
}
</style>
""", unsafe_allow_html=True)

if "session" not in st.session_state:
    st.session_state.session = InterviewSession()
if "groq_error" not in st.session_state:
    st.session_state.groq_error = ""

session: InterviewSession = st.session_state.session
groq = GroqService()


MELO_AVATAR_SVG = """
<svg viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <circle cx="24" cy="24" r="24" fill="#EFF6FF"/>
  <path d="M7 45c1.7-8.3 7.7-12.5 17-12.5S39.3 36.7 41 45" fill="#1D4ED8"/>
  <path d="M14 20c0-8.1 4.1-12.3 10-12.3S34 11.9 34 20v5.3c0 6.1-4.1 10.1-10 10.1s-10-4-10-10.1z" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="1.2"/>
  <path d="M13.8 20c-.6-8.3 3.8-13.5 10.6-13.5 5.2 0 9.5 3.2 10 10.2-2.2-1.1-3.6-3.1-4.1-5.3-3.4 3.5-8.7 5.6-16.5 5.5z" fill="#0B1B3F"/>
  <path d="M19.2 23.2h.2m9.2 0h.2" stroke="#0B1B3F" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M21 29c1.8 1.4 4.2 1.4 6 0" fill="none" stroke="#1D4ED8" stroke-width="1.5" stroke-linecap="round"/>
</svg>
"""


def melo_message_markup(message: str) -> str:
    safe_message = html.escape(message).replace("\n", "<br>")
    return (
        '<div class="chat-row assistant">'
        f'<div class="melo-avatar">{MELO_AVATAR_SVG}</div>'
        '<div class="chat-content"><span class="chat-name">Melo</span>'
        f'<div class="chat-bubble">{safe_message}</div></div></div>'
    )


def candidate_message_markup(message: str, candidate_name: str) -> str:
    safe_message = html.escape(message).replace("\n", "<br>")
    initial = html.escape(candidate_name.strip()[:1].upper() or "Y")
    return (
        '<div class="chat-row user">'
        f'<div class="chat-content"><span class="chat-name">{html.escape(candidate_name)}</span>'
        f'<div class="chat-bubble">{safe_message}</div></div>'
        f'<div class="candidate-avatar">{initial}</div></div>'
    )


def typing_message_markup() -> str:
    return (
        '<div class="chat-row assistant">'
        f'<div class="melo-avatar">{MELO_AVATAR_SVG}</div>'
        '<div class="chat-content"><span class="chat-name">Melo</span>'
        '<div class="chat-bubble"><div class="typing-line">'
        '<span class="typing-dots"><i></i><i></i><i></i></span>'
        '<span>Melo is typing...</span></div></div></div></div>'
    )


def render_dashboard_header() -> None:
    auth_user = st.session_state.auth_user
    identity = "Demo session" if auth_user.get("is_demo") else auth_user["email"]
    phase = {
        "candidate_details": "Candidate details",
        "resume_upload": "Resume upload",
        "resume_review": "Resume review",
        "mode_select": "Interview mode",
        "interview": "Practice interview",
        "video_interview": "Video interview",
        "evaluating": "Reviewing answers",
        "results": "Your results",
    }.get(session.status, "Interview practice")

    with st.container(key="dashboard-topbar"):
        brand, status, account = st.columns([1.15, 1.1, 2.2])
        with brand:
            st.markdown(
                """
                <div class="dashboard-brand">
                  <span class="dashboard-brand-mark">
                    <svg viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                      <path d="M5 18V6l7 8 7-8v12"/><path d="M5 18h14"/>
                    </svg>
                  </span>
                  <span>AI Interviewer</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with status:
            st.markdown(
                f'<div class="topbar-context"><strong>{html.escape(phase)}</strong>Practice space</div>',
                unsafe_allow_html=True,
            )
        with account:
            identity_column, clear_column, signout_column = st.columns([1.5, 1, 1])
            with identity_column:
                st.markdown(
                    f"""
                    <div class="account-identity">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                        <circle cx="12" cy="8" r="3.5"/><path d="M5 20v-1.5a7 7 0 0 1 14 0V20z"/>
                      </svg>
                      <span>{html.escape(identity)}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with clear_column:
                if st.button("Clear data", help="Clear the current interview session", use_container_width=True):
                    st.session_state.session = InterviewSession()
                    st.session_state.groq_error = ""
                    st.rerun()
            with signout_column:
                if st.button("Sign out", use_container_width=True):
                    sign_out()
                    st.switch_page("landing.py")


render_dashboard_header()
if session.status != "interview":
    st.markdown(
        """
        <section class="dashboard-intro">
          <div class="dashboard-kicker">AI Interviewer</div>
          <h1>Practice the interview that matters.</h1>
          <p>Resume-aware questions, thoughtful practice, and clear feedback on what to work on next.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

def switch_status(status: str):
    session.status = status
    st.rerun()

if session.status == "candidate_details":
    left, right = st.columns([1.4, 1])
    with left:
        with st.container(key="candidate-details-card"):
            st.subheader("Candidate details")
            st.write("Tell Melo which role you want to practise for.")
            name = st.text_input("Full name", value=session.candidate_name)
            role = st.text_input("Target role", value=session.target_role)
            if st.button("Continue", type="primary", use_container_width=True):
                errors = []
                if not name.strip():
                    errors.append("Please enter your name.")
                elif len(name) > 100:
                    errors.append("Your name must be 100 characters or fewer.")
                if not role.strip():
                    errors.append("Please enter the role you are applying for.")
                elif len(role) > 100:
                    errors.append("The target role must be 100 characters or fewer.")
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    session.candidate_name = name.strip()
                    session.target_role = role.strip()
                    session.status = "resume_upload"
                    st.rerun()
    with right:
        with st.container(key="candidate-expectations-card"):
            st.subheader("Your practice, step by step")
            st.write("Upload a text-readable PDF resume.")
            st.write("Review the extracted profile.")
            st.write("Answer six role-aware questions.")
            st.write("Get a score and structured feedback.")
            st.caption("Resume and answers stay in this current interview session.")

elif session.status == "resume_upload":
    with st.container(key="workflow-card"):
        st.subheader("Add your resume")
        st.caption("PDF format only · Maximum 5 MB · Text-readable PDFs")
        uploaded = st.file_uploader("Choose a PDF resume", type=["pdf"])
        if st.button("Upload and analyse", type="primary", disabled=uploaded is None):
            try:
                payload = validate_pdf(uploaded, SETTINGS.max_upload_mb)
                with st.spinner("Extracting resume text..."):
                    resume_text = extract_pdf_text(payload)
                resume_text = resume_text[:SETTINGS.max_resume_chars]
                session.resume_text = resume_text
                with st.spinner("Analysing the resume..."):
                    try:
                        session.resume_summary = groq.analyze_resume(resume_text, session.target_role)
                        st.session_state.groq_error = ""
                    except GroqServiceError as exc:
                        st.session_state.groq_error = str(exc)
                        session.resume_summary = fallback_analysis(resume_text, session.target_role)
                session.status = "resume_review"
                st.rerun()
            except PDFValidationError as exc:
                st.error(str(exc))

elif session.status == "resume_review":
    with st.container(key="workflow-card"):
        st.subheader("Resume review")
        if st.session_state.groq_error:
            st.warning(st.session_state.groq_error + " A local limited summary is shown.")
        summary = session.resume_summary
        st.write(summary.get("summary", "Resume summary unavailable."))
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Skills**")
            st.write(", ".join(summary.get("skills", [])) or "No specific skills extracted.")
            st.markdown("**Experience**")
            st.write("\n".join(f"- {item}" for item in summary.get("experience", [])) or "None identified.")
        with c2:
            st.markdown("**Education**")
            st.write("\n".join(f"- {item}" for item in summary.get("education", [])) or "None identified.")
            st.markdown("**Projects**")
            st.write("\n".join(f"- {item}" for item in summary.get("projects", [])) or "None identified.")
        st.markdown("**Topics to explore**")
        st.write(", ".join(summary.get("topics_to_explore", [])) or "Role fundamentals.")
        if st.button("Continue to interview mode", type="primary"):
            session.status = "mode_select"
            st.rerun()

elif session.status == "mode_select":
    st.markdown('<div class="dashboard-intro"><h2>Choose your interview mode</h2><p>Select how you would like to practise.</p></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        with st.container(key="mode-text-card"):
            st.subheader("Text interview")
            st.write("Answer interview questions in writing. Reliable and accessible.")
            if st.button("Start text interview", type="primary", use_container_width=True):
                session.interview_mode = "text"
                session.status = "interview"
                st.rerun()
    with c2:
        with st.container(key="mode-video-card"):
            st.subheader("Beyond Presence video interview")
            st.write("Open your configured Managed Agent for a live video conversation.")
            avatar = avatar_status()
            if avatar["available"]:
                if st.button("Start video interview", type="primary", use_container_width=True):
                    session.interview_mode = "video"
                    session.status = "video_interview"
                    st.rerun()
                st.caption("Conversation transcript and insights are available in Beyond Presence Studio.")
            else:
                st.info(avatar["message"])

elif session.status == "video_interview":
    with st.container(key="workflow-card"):
        st.subheader("Beyond Presence video interview")
        agent_url = managed_agent_url()
        if not agent_url:
            st.error("Beyond Presence agent ID is missing. Set BEYOND_PRESENCE_AGENT_ID and restart the app.")
        else:
            st.caption(
                "Your conversation is hosted by Beyond Presence. Allow camera and microphone access when prompted."
            )
            components.html(
                f"""
                <div id="agent-container" style="width:100%; height:600px;"></div>
                <script>
                  (function () {{
                    const container = document.getElementById("agent-container");
                    const iframe = document.createElement("iframe");
                    iframe.src = {json.dumps(agent_url)};
                    iframe.style.width = "100%";
                    iframe.style.height = "100%";
                    iframe.style.border = "none";
                    iframe.allow = "camera; microphone; fullscreen";
                    iframe.allowFullscreen = true;
                    container.appendChild(iframe);
                  }})();
                </script>
                """,
                height=620,
                scrolling=False,
            )
            st.info(
                "On the Free plan, the video conversation transcript and insights stay in Beyond Presence Studio. "
                "They are not sent back here, so this app will not generate a scorecard for this video session."
            )
        if st.button("Return to interview mode"):
            session.status = "mode_select"
            st.rerun()

elif session.status == "interview":
    current_index = next((i for i, turn in enumerate(session.turns) if not turn.answer), None)
    history_end = len(session.turns) if current_index is None else current_index
    question_position = current_index + 1 if current_index is not None else len(session.turns) + 1
    question_rendered = False
    with st.container(key="interview-chat"):
        with st.container(key="chat-header"):
            profile_column, progress_column = st.columns([1.3, 1])
            with profile_column:
                st.markdown(
                    f"""
                    <div class="chat-profile">
                      <div class="melo-avatar">{MELO_AVATAR_SVG}</div>
                      <div class="chat-profile-copy">
                        <strong>Melo</strong>
                        <small>AI INTERVIEWER</small>
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with progress_column:
                st.markdown(
                    f"""
                    <div class="chat-progress-pill">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                        <circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>
                      </svg>
                      <span>Question {min(question_position, SETTINGS.interview_question_count)} of {SETTINGS.interview_question_count}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        with st.container(key="chat-context"):
            st.markdown(
                f"""
                <p class="chat-context-copy">
                  Practise for your {html.escape(session.target_role)} role. Take your time and use specific examples where you can.
                </p>
                <div class="chat-context-pill">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                    <path d="M5 5h14v14H5z"/><path d="M8 9h8M8 12h8M8 15h5"/>
                  </svg>
                  <span>Text interview · one question at a time</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with st.container(key="chat-transcript"):
            greeting = (
                f"Hi {session.candidate_name}. I'm Melo. "
                f"Let's practise for your {session.target_role} role. "
                "I'll ask one question at a time; take a moment to think through each answer."
            )
            st.markdown(melo_message_markup(greeting), unsafe_allow_html=True)
            for previous_turn in session.turns[:history_end]:
                if previous_turn.answer:
                    st.markdown(
                        melo_message_markup(previous_turn.question),
                        unsafe_allow_html=True,
                    )
                    st.markdown(
                        candidate_message_markup(
                            previous_turn.answer,
                            session.candidate_name,
                        ),
                        unsafe_allow_html=True,
                    )

            if current_index is None:
                if len(session.turns) < SETTINGS.interview_question_count:
                    next_sequence = len(session.turns) + 1
                    typing_slot = st.empty()
                    typing_slot.markdown(
                        typing_message_markup(),
                        unsafe_allow_html=True,
                    )
                    time.sleep(1.4)
                    try:
                        question = groq.generate_question(
                            session.target_role,
                            session.resume_summary,
                            session.turns,
                        )
                    except GroqServiceError as exc:
                        st.session_state.groq_error = str(exc)
                        question = fallback_question(
                            session.target_role,
                            session.resume_summary,
                            next_sequence,
                        )
                    session.turns.append(InterviewTurn(
                        turn_id=str(next_sequence),
                        question=question,
                        sequence_number=next_sequence,
                    ))
                    current_index = len(session.turns) - 1
                    question_rendered = True
                    turn = session.turns[current_index]
                    typing_slot.markdown(
                        melo_message_markup(turn.question),
                        unsafe_allow_html=True,
                    )
                else:
                    session.status = "evaluating"
                    st.rerun()

            turn = session.turns[current_index]
            if not question_rendered:
                st.markdown(
                    melo_message_markup(turn.question),
                    unsafe_allow_html=True,
                )

        with st.container(key="chat-composer"):
            with st.form(key=f"answer_form_{turn.turn_id}", clear_on_submit=False):
                answer_column, send_column = st.columns([1, 0.22])
                with answer_column:
                    answer = st.text_area(
                        "Your answer",
                        key=f"answer_{turn.turn_id}",
                        height=72,
                        placeholder="Write your answer...",
                        label_visibility="collapsed",
                    )
                with send_column:
                    submitted = st.form_submit_button(
                        "Send",
                        type="primary",
                        use_container_width=True,
                        help="Send your answer",
                    )
            if submitted and not answer.strip():
                st.error("Please enter an answer before continuing.")
            st.caption("Your answer stays in this session until you clear it or sign out.")
    if submitted and answer.strip():
        turn.answer = answer.strip()
        st.rerun()

elif session.status == "evaluating":
    with st.spinner("Melo is reviewing your answers..."):
        try:
            evaluation = groq.evaluate(session.target_role, session.resume_summary, session.turns)
        except GroqServiceError as exc:
            st.session_state.groq_error = str(exc)
            evaluation = fallback_evaluation(session.turns)
    score = overall_score(evaluation["dimension_scores"], evaluation["unassessed"])
    st.session_state.result = {
        "overall_score": score,
        **evaluation,
    }
    session.completed_at = __import__("datetime").datetime.utcnow()
    session.status = "results"
    st.rerun()

elif session.status == "results":
    result = st.session_state.get("result")
    if not result:
        session.status = "candidate_details"
        st.rerun()
    with st.container(key="results-card"):
        st.subheader("Your practice scorecard")
        if st.session_state.groq_error:
            st.warning(st.session_state.groq_error + " Local fallback feedback is displayed.")
        c1, c2 = st.columns([1, 3])
        with c1:
            st.markdown(f'<div class="score">{result["overall_score"]}</div>', unsafe_allow_html=True)
            st.caption("Overall practice score · 0–100")
        with c2:
            st.markdown("**Feedback summary**")
            st.write(result["feedback_summary"])
        st.divider()
        names = {
            "relevance": "Relevance",
            "role_knowledge": "Role knowledge",
            "clarity": "Clarity",
            "examples": "Use of examples",
            "problem_solving": "Problem solving",
        }
        dims = st.columns(len(names))
        for (key, label), column in zip(names.items(), dims):
            with column:
                value = "N/A" if key in result["unassessed"] else f'{result["dimension_scores"][key]}%'
                st.metric(label, value)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**What went well**")
            for item in result["strengths"]:
                st.write(f"- {item}")
        with c2:
            st.markdown("**What to improve**")
            for item in result["improvements"]:
                st.write(f"- {item}")
        st.caption("This is AI-generated practice feedback, not a definitive measure of employability.")
        if st.button("Practise again", type="primary"):
            st.session_state.session = InterviewSession()
            st.session_state.groq_error = ""
            st.session_state.pop("result", None)
            st.rerun()
