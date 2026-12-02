import streamlit as st

def render(user):
    st.title("Settings")
    st.caption("Application preferences and account security.")
    st.info("Manage your Gemini API key in Codespaces Secrets or local Streamlit secrets. Never paste it into chat or commit it to Git.")
    st.write("Signed in as:", user.get("email", ""))
