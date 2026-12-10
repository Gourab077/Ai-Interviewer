"""Login page for existing AI Interviewer accounts."""

import streamlit as st

from src.auth_service import authenticate_user
from src.auth_ui import render_auth_layout, start_demo_session


st.set_page_config(
    page_title="Log in | AI Interviewer",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if st.session_state.get("auth_user"):
    st.switch_page("app.py")


def render_login_form() -> None:
    with st.form("login_form"):
        email = st.text_input("Email address", max_chars=254, placeholder="you@example.com")
        password = st.text_input("Password", type="password", max_chars=128)
        submitted = st.form_submit_button("Log in", type="primary", use_container_width=True)

    if submitted:
        account_email = authenticate_user(email, password)
        if account_email is None:
            st.error("The email or password is incorrect.")
        else:
            st.session_state["auth_user"] = {
                "email": account_email,
                "is_demo": False,
            }
            st.session_state["_auth_redirect_to_dashboard"] = True
            st.rerun()

    st.markdown('<div class="auth-divider">or</div>', unsafe_allow_html=True)
    st.button(
        "Try Demo",
        key="login_try_demo",
        use_container_width=True,
        on_click=start_demo_session,
    )
    st.markdown(
        '<div class="auth-links"><span>New here?</span></div>',
        unsafe_allow_html=True,
    )
    st.page_link("signup.py", label="Create an account")
    st.page_link("landing.py", label="Back to home")
    st.markdown(
        '<div class="auth-safety">Passwords are stored as salted, one-way hashes. This prototype does not provide email verification or password recovery.</div>',
        unsafe_allow_html=True,
    )


render_auth_layout(
    title="Welcome back",
    description="Log in to continue to your interview dashboard.",
    render_form=render_login_form,
)
