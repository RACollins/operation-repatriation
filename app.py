import streamlit as st

st.set_page_config(page_title="My App", layout="centered")
st.title("Hello, Streamlit!")

name = st.text_input("What's your name?")
if name:
    st.write(f"Welcome, {name}!")
