import streamlit as st
from modules.evaluation_repository import list_evaluations
from modules.analytics import summarize_scores
from modules.database import DATABASE_PATH

def render(user):
    st.title(f"Welcome back, {user.get('display_name','there')}!")
    st.caption("Assess. Understand. Improve. Excel.")
    rows=list_evaluations(DATABASE_PATH,owner_id=user["id"],limit=300)
    summary=summarize_scores(rows)
    a,b,c=st.columns(3)
    a.metric("Total evaluations",summary["count"])
    b.metric("Average score",f"{summary['average']}/100" if summary["average"] is not None else "—")
    c.metric("Best score",f"{summary['best']}/100" if summary["best"] is not None else "—")
    st.info("Use the navigation to evaluate submissions, practice coding, prepare for interviews and review your progress.")
