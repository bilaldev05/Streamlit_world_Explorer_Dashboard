import streamlit as st
from utils import load_data, get_ai_insights

st.title("🧠 AI Data Analyst")

df = load_data()

if st.button("Generate Insights"):
    with st.spinner("Analyzing dataset..."):
        result = get_ai_insights(df)

    st.success("Insights Ready")
    st.markdown(result)