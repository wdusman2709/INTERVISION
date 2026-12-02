import streamlit as st

def render(user):
    st.title("Profile")
    st.write(f"**Name:** {user.get('display_name','User')}")
    st.write(f"**Email:** {user.get('email','')}")
    st.caption("Account credentials are managed by the INTERVISION account service.")
