import streamlit as st

# =========================
# MUST BE FIRST STREAMLIT CALL
# =========================
st.set_page_config(page_title="🌍 Global Intelligence", layout="wide")

# =========================
# CUSTOM BLOOMBERG STYLE UI
# =========================
st.markdown("""
<style>
/* Background */
.stApp {
    background-color: #000000;
    color: #FFFFFF;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0a0a0a;
}

/* Headings */
h1, h2, h3 {
    color: #FF9900;
    font-weight: 600;
}

/* KPI cards */
[data-testid="metric-container"] {
    background-color: #111111;
    border: 1px solid #FF9900;
    padding: 10px;
    border-radius: 6px;
}

/* Buttons */
.stButton>button {
    background-color: #FF9900;
    color: black;
    border-radius: 4px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: #111111;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.title("🌍 Global Intelligence Platform")
st.markdown("### Navigate using the sidebar")