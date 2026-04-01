"""Anomaly Dashboard"""
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🚨 Anomaly Detection")
df = pd.read_csv('data/timeseries.csv')
df['anomaly'] = (df['metric_1'] < 70) | (df['metric_1'] > 130)

col1, col2 = st.columns(2)
with col1: st.metric("Total Records", len(df))
with col2: st.metric("Anomalies", df['anomaly'].sum())

fig = px.scatter(df, x='metric_1', y='metric_2', color='anomaly', title='Detected Anomalies')
st.plotly_chart(fig, use_container_width=True)
