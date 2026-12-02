import streamlit as st, json
from modules.evaluation_repository import list_evaluations
from modules.database import DATABASE_PATH
from modules.learning_engine import recommendations

def render(user):
 st.title("Learning Center"); rows=list_evaluations(DATABASE_PATH,owner_id=user["id"],limit=1)
 if not rows: st.info("Complete an evaluation to receive learning recommendations."); return
 result=json.loads(rows[0]["result_json"])
 for item in recommendations(result): st.markdown(f"**{item['area']}** — {item['action']}")
 if not recommendations(result): st.success("No priority gaps identified in your latest evaluation.")
