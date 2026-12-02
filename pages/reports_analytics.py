import streamlit as st, pandas as pd
from modules.evaluation_repository import list_evaluations
from modules.database import DATABASE_PATH
from modules.export_service import rows_to_csv

def render(user):
 st.title("Reports & Analytics"); rows=list_evaluations(DATABASE_PATH,owner_id=user["id"],limit=300)
 if not rows: st.info("Reports will appear after your first completed evaluation."); return
 st.dataframe(pd.DataFrame([{ "Date":r["created_at"],"Type":r["evaluation_type"],"Score":r["overall_score"],"Prompt":r["prompt"][:100]} for r in rows]),use_container_width=True,hide_index=True)
 st.download_button("Export CSV",rows_to_csv(rows),"intervision-report.csv","text/csv")
