import streamlit as st

def show_kpis(df, metric):
    col1, col2, col3, col4 = st.columns(4)

    top_country = df.sort_values(metric, ascending=False).iloc[0]

    col1.metric("🌍 Countries", df["country"].nunique())
    col2.metric("📊 Avg GDP", f"{df['gdp'].mean():,.0f}")
    col3.metric("🏆 Top Country", top_country["country"])
    col4.metric("📈 Value", f"{top_country[metric]:,.0f}")