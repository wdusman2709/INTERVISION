import streamlit as st
from modules.interview_engine import build_session

def render(user):
 st.title("Interview Studio"); st.caption("Prepare with structured practice prompts.")
 topic=st.text_input("Role or topic","Python development"); count=st.slider("Questions",1,5,5)
 if st.button("Generate practice session",type="primary"):
  st.session_state.practice_questions=build_session(topic,count)
 for i,q in enumerate(st.session_state.get("practice_questions",[]),1):
  with st.expander(f"Question {i}",expanded=(i==1)): st.write(q); st.text_area("Your response",key=f"practice_answer_{i}")
 st.info("Voice/video interview simulation is intentionally deferred; this text-based studio is ready for extension.")
