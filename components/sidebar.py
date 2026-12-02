import streamlit as st
from config.navigation import get_navigation

def render_sidebar(current_page):
    with st.sidebar:
        st.markdown("# 🧠 INTERVISION")
        st.caption("INTELLIGENCE PLATFORM")
        for key, label, icon in get_navigation():
            if st.button(f"{icon}  {label}", key=f"shell_nav_{key}", use_container_width=True,
                         type="primary" if key == current_page else "secondary"):
                st.session_state.page = key
                st.rerun()
        st.divider()
        st.caption("Secure • AI-powered • Insight-driven")
