import streamlit as st

def render_header(user):
    a,b=st.columns([4,1])
    with a: st.caption("INTERVISION / INTELLIGENCE")
    with b: st.caption(user.get("display_name", "User"))
