import streamlit as st


def logout():
    """Logout function to log out the user."""
    st.write(f"Logged in as **{st.session_state.username}**")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


def main():
    logout()


if __name__ == "__main__":
    main()
