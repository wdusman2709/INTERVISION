import streamlit as st
from modules.assessments import create_assessment,list_assessments
from modules.database import DATABASE_PATH

def render(user):
 st.title("Assessment Center")
 st.caption("Create and organize reusable assessments.")
 with st.form("assessment_create"):
  title=st.text_input("Assessment title"); category=st.selectbox("Category",["Academic","Technical","Professional","General"]); prompt=st.text_area("Task or prompt"); submitted=st.form_submit_button("Save assessment")
 if submitted:
  try: create_assessment(DATABASE_PATH,user["id"],title,category,prompt); st.success("Assessment saved.")
  except ValueError as e: st.error(str(e))
 st.subheader("Your assessment library"); rows=list_assessments(DATABASE_PATH,user["id"])
 if rows: st.dataframe(rows,use_container_width=True,hide_index=True)
 else: st.info("Your saved assessments will appear here.")
