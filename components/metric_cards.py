import streamlit as st

def render_metrics(items):
    cols=st.columns(len(items))
    for col,(label,value,delta) in zip(cols,items): col.metric(label,value,delta)
