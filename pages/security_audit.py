import streamlit as st
from modules.audit import list_events,record_event
from modules.database import DATABASE_PATH

def render(user):
 st.title("Security & Audit"); st.caption("Account-scoped activity trail and deployment security guidance.")
 if st.button("Record dashboard access event"): record_event(DATABASE_PATH,user["id"],"dashboard_access","User opened Security & Audit"); st.success("Event recorded.")
 rows=list_events(DATABASE_PATH)
 if rows: st.dataframe(rows,use_container_width=True,hide_index=True)
 else: st.info("No audit events recorded yet.")
 st.markdown("**Security checklist**: keep secrets outside Git, rotate exposed keys, use HTTPS, back up the database, and restrict production access.")
