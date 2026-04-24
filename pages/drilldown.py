import streamlit as st
import plotly.express as px
from utils import load_data

st.title("🔍 COUNTRY TERMINAL")

df = load_data()

country = st.selectbox("Select Country", df["country"].unique())
metric = st.selectbox("Metric", df.columns[3:])

data = df[df["country"] == country]

col1, col2 = st.columns([2,1])

with col1:
    fig = px.line(data, x="year", y=metric, markers=True)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.metric("Latest Value", data.iloc[-1][metric])
    st.metric("Population", f"{data.iloc[-1]['population']:,.0f}")

st.dataframe(data)