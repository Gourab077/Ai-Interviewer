"""Account creation page for AI Interviewer."""

import streamlit as st

from src.auth_service import AccountError, create_account
from src.auth_ui import render_auth_layout


st.set_page_config(
    page_title="Create account | AI Interviewer",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if st.session_state.get("auth_user"):
    st.switch_page("app.py")


def render_signup_form() -> None:
    with st.form("signup_form"):
        email = st.text_input("Email address", max_chars=254, placeholder="you@example.com")
        password = st.text_input(
            "Create password",
            type="password",
            max_chars=128,
            help="Use at least 10 characters.",
        )
        confirm_password = st.text_input(
            "Confirm password",
            type="password",
            max_chars=128,
        )
        submitted = st.form_submit_button(
            "Create account",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        if password != confirm_password:
            st.error("The passwords do not match.")
            return
        try:
            account_email = create_account(email, password)
        except AccountError as exc:
            st.error(str(exc))
            return

        st.session_state["auth_user"] = {
            "email": account_email,
            "is_demo": False,
        }
        st.session_state["_auth_redirect_to_dashboard"] = True
        st.rerun()

    st.markdown(
        '<div class="auth-links"><span>Already have an account?</span></div>',
        unsafe_allow_html=True,
    )
    st.page_link("login.py", label="Log in")
    st.page_link("landing.py", label="Back to home")
    st.markdown(
        '<div class="auth-safety">Your password is stored as a salted, one-way hash in this app instance. No email verification or password recovery is available in this prototype.</div>',
        unsafe_allow_html=True,
    )


render_auth_layout(
    title="Create your account",
    description="Use your email and a password to save your account for this app instance.",
    render_form=render_signup_form,
)
