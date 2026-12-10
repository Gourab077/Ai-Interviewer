"""Native multipage entry point with public auth pages and a protected dashboard."""

import streamlit as st


pages = [
    st.Page("landing.py", title="Home", default=True),
    st.Page("login.py", title="Log in", url_path="login"),
    st.Page("signup.py", title="Create account", url_path="signup"),
]

if st.session_state.get("auth_user"):
    pages.append(st.Page("app.py", title="Dashboard"))

st.navigation(pages, position="hidden").run()
