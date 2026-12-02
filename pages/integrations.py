import streamlit as st
from integrations.github_integration import status
from modules.notifications import system_status

def render(user):
 st.title("API & Integrations"); st.subheader("AI provider"); st.success("Gemini provider available through the Universal Evaluator.")
 st.subheader("GitHub"); st.write(status()["message"])
 st.subheader("Platform status"); st.json(system_status())
 st.info("Optional FastAPI service: install requirements-api.txt, then run uvicorn api.main:app --host 0.0.0.0 --port 8000")
