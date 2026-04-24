import streamlit as st
import plotly.express as px
from utils import load_data

st.title("📊 COMPARISON TERMINAL")

df = load_data()

countries = st.multiselect("Select Countries", df["country"].unique())
metric = st.selectbox("Metric", df.columns[3:])

filtered = df[df["country"].isin(countries)]

fig = px.bar(filtered, x="country", y=metric, color="country")

st.plotly_chart(fig, use_container_width=True)