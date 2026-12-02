import streamlit as st
from modules.evaluation_repository import list_evaluations
from modules.analytics import summarize_scores
from components.charts import score_trend
from components.metric_cards import render_metrics
from modules.database import DATABASE_PATH

def render(user):
 st.title("Performance Intelligence"); rows=list_evaluations(DATABASE_PATH,owner_id=user["id"],limit=300); s=summarize_scores(rows)
 render_metrics([("Evaluations",s["count"],None),("Average score",f"{s['average']}/100" if s['average'] is not None else "—",None),("Best score",f"{s['best']}/100" if s['best'] is not None else "—",None)])
 st.subheader("Score progression"); score_trend(rows)
