import streamlit as st
import pandas as pd
import plotly.express as px

def score_trend(rows):
    if not rows: st.info("Complete evaluations to build your performance trend."); return
    df=pd.DataFrame(rows).sort_values("created_at")
    fig=px.line(df,x="created_at",y="overall_score",markers=True,range_y=[0,100],template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig,use_container_width=True)
