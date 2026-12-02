import hmac
import time

import streamlit as st

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""


def check_credentials(username: str, password: str) -> bool:
    users = st.secrets.get("users", {})
    if username not in users:
        return False
    return hmac.compare_digest(password, users[username])


def show_login():
    _left_margin, main_content, _right_margin = st.columns([1, 1, 1])
    with main_content, st.form("login_form"):
        # TODO: Add logo
        # st.image("data/assets/logo.png")
        username = st.text_input("Username").strip()
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if submitted:
        if check_credentials(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid username or password.")


def main():
    if not st.session_state.logged_in:
        show_login()
        st.stop()

    """ _left_margin, main_content, _right_margin = st.columns([1, 1, 1])
    with main_content:
        # st.image("data/assets/logo.png")  # TODO: Add logo
        st.write(f"Logged in as **{st.session_state.username}**")
        if st.button("Log out"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun() """


if __name__ == "__main__":
    main()
