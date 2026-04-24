import streamlit as st
from utils import load_data
from components.kpi_cards import show_kpis
from components.charts import world_map, top_bar, trend_line

st.title("🌍 Global Intelligence Dashboard")

df = load_data()

# FILTERS
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Region",
    df["region"].unique(),
    default=df["region"].unique()
)

metric = st.sidebar.selectbox(
    "Metric",
    ["gdp","population","life_expectancy","inflation","unemployment","literacy_rate"]
)

year = st.sidebar.slider(
    "Year",
    int(df["year"].min()),
    int(df["year"].max()),
    int(df["year"].max())
)

top_n = st.sidebar.slider("Top N", 5, 15, 10)

filtered = df[
    (df["region"].isin(regions)) &
    (df["year"] == year)
]

# KPI
show_kpis(filtered, metric)

# MAP
st.plotly_chart(world_map(df, metric, year), use_container_width=True)

# BAR
st.plotly_chart(top_bar(filtered, metric, top_n), use_container_width=True)

# TREND
trend_df = df[df["country"].isin(filtered["country"])]
st.plotly_chart(trend_line(trend_df, metric), use_container_width=True)