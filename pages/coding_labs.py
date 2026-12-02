import streamlit as st
from modules.coding_engine import inspect_python

def render(user):
 st.title("Coding Lab"); st.caption("Practice code explanations and validate Python syntax safely.")
 code=st.text_area("Python code",height=260,placeholder="def solve():\n    return 42")
 if st.button("Check syntax",type="primary"):
  result=inspect_python(code)
  (st.success if result["valid"] else st.error)(result["message"])
  if result["valid"]: st.caption(f"Functions: {result['functions']} · Classes: {result['classes']}")
 st.warning("For security, submitted code is parsed but never executed on the server.")
 st.page_link("#",label="To receive AI feedback, open Universal Evaluator from the sidebar.")
