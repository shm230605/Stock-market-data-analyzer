import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="Stock Dashboard", layout="wide")

# Custom CSS (for professional look)
st.markdown("""
    <style>
    body {
        background-color: #0e1117;
    }
    .metric {
        font-size: 18px;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("📊 Stock Analyzer")
symbol = st.sidebar.text_input("Enter Stock Symbol", "AAPL")

# Fetch data
data = yf.download(symbol, period="6mo")

# Title
st.title(f"📈 {symbol} Stock Dashboard")

# Metrics
col1, col2, col3 = st.columns(3)

latest = data.iloc[-1]

col1.metric("Open", round(latest["Open"], 2))
col2.metric("High", round(latest["High"], 2))
col3.metric("Low", round(latest["Low"], 2))

# Chart
fig = go.Figure()

fig.add_trace(go.Candlestick(
    x=data.index,
    open=data['Open'],
    high=data['High'],
    low=data['Low'],
    close=data['Close']
))

fig.update_layout(
    template="plotly_dark",
    height=600
)

st.plotly_chart(fig, use_container_width=True)

# Table
st.subheader("Recent Data")
st.dataframe(data.tail(10))