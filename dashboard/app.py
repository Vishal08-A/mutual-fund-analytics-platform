
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed"

st.set_page_config(
    page_title="Bluestock | Mutual Fund Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)

    performance = pd.read_csv(
        PROCESSED_PATH / "performance_metrics.csv"
    )

    concentration = pd.read_csv(
        PROCESSED_PATH / "portfolio_concentration.csv"
    )

    sector = pd.read_csv(
        PROCESSED_PATH / "sector_allocation.csv"
    )

    nav = pd.read_sql_query("""
        SELECT n.date, f.scheme_name, n.nav
        FROM fact_nav n
        JOIN dim_fund f ON n.amfi_code = f.amfi_code
        ORDER BY n.date
    """, conn)

    transactions = pd.read_sql_query("""
        SELECT *
        FROM fact_transactions
    """, conn)

    conn.close()

    nav["date"] = pd.to_datetime(nav["date"])

    return performance, concentration, sector, nav, transactions


performance, concentration, sector, nav, transactions = load_data()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Bluestock Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Fund Performance",
        "NAV Trends",
        "Investor Activity",
        "Portfolio Analytics"
    ]
)

st.sidebar.caption("Mutual Fund Analytics | 2026")

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.title("📊 Mutual Fund Analytics Dashboard")
    st.write("Historical performance, investor activity and portfolio insights.")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Funds Analysed", performance["scheme_name"].nunique())
    col2.metric("NAV Records", len(nav))
    col3.metric("Transaction Records", len(transactions))
    col4.metric("Portfolio Records", len(concentration))

    st.subheader("Top 10 Funds by Sharpe Ratio")

    top_funds = performance.nlargest(10, "Sharpe Ratio")

    fig = px.bar(
        top_funds,
        x="Sharpe Ratio",
        y="scheme_name",
        orientation="h",
        title="Risk-Adjusted Fund Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# FUND PERFORMANCE
# --------------------------------------------------

elif page == "Fund Performance":

    st.title("Fund Performance Analysis")

    st.dataframe(
        performance.sort_values("Sharpe Rank"),
        use_container_width=True
    )

# --------------------------------------------------
# NAV TRENDS
# --------------------------------------------------

elif page == "NAV Trends":

    st.title("NAV Trends")

    schemes = sorted(nav["scheme_name"].unique())

    selected = st.selectbox("Select Mutual Fund", schemes)

    filtered = nav[nav["scheme_name"] == selected]

    fig = px.line(
        filtered,
        x="date",
        y="nav",
        title=f"NAV History — {selected}"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# INVESTOR ACTIVITY
# --------------------------------------------------

elif page == "Investor Activity":

    st.title("Investor Transaction Analysis")

    st.write("Transaction distribution")

    st.dataframe(transactions.head(20), use_container_width=True)

# --------------------------------------------------
# PORTFOLIO ANALYTICS
# --------------------------------------------------

elif page == "Portfolio Analytics":

    st.title("Portfolio Analytics")

    st.subheader("Sector Allocation")

    fig = px.bar(
        sector,
        x="weight_pct",
        y="sector",
        orientation="h",
        title="Average Portfolio Weight by Sector"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Portfolio Concentration")

    st.dataframe(concentration, use_container_width=True)
