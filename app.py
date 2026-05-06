import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from ta.trend import SMAIndicator, EMAIndicator
from ta.momentum import RSIIndicator

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Pro Stock Dashboard",
    layout="wide",
    page_icon="📈"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-color: #0e1117;
    color: white;
}
.sidebar .sidebar-content {
    background-color: #111827;
}
.metric-card {
    background: #1f2937;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")

ticker = st.sidebar.text_input("Stock Symbol", "AAPL")
period = st.sidebar.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "5y"])
interval = st.sidebar.selectbox("Interval", ["1d", "1h"])

show_sma = st.sidebar.checkbox("Show SMA", True)
show_ema = st.sidebar.checkbox("Show EMA", True)

# ---------------- TITLE ----------------
st.title(f"📊 {ticker.upper()} Professional Dashboard")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data(ticker, period, interval):
    return yf.download(ticker, period=period, interval=interval)

data = load_data(ticker, period, interval)

if data.empty:
    st.error("❌ Invalid stock or no data")
    st.stop()

# ---------------- CLEAN DATA ----------------
def fix_series(col):
    if isinstance(col, pd.DataFrame):
        return col.iloc[:, 0]
    return col

close = fix_series(data['Close'])
open_ = fix_series(data['Open'])
high = fix_series(data['High'])
low = fix_series(data['Low'])
volume = fix_series(data['Volume'])

# ---------------- INDICATORS ----------------
data['SMA'] = SMAIndicator(close=close, window=20).sma_indicator()
data['EMA'] = EMAIndicator(close=close, window=20).ema_indicator()
data['RSI'] = RSIIndicator(close=close, window=14).rsi()

# ---------------- METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

current_price = float(close.iloc[-1])
highest = float(high.max())
lowest = float(low.min())
avg_volume = float(volume.mean())

col1.metric("💰 Price", f"${current_price:.2f}")
col2.metric("📈 High", f"${highest:.2f}")
col3.metric("📉 Low", f"${lowest:.2f}")
col4.metric("📊 Avg Volume", f"{avg_volume:,.0f}")

# ---------------- MAIN CHART ----------------
fig = go.Figure()

# Candlestick
fig.add_trace(go.Candlestick(
    x=data.index,
    open=open_,
    high=high,
    low=low,
    close=close,
    name="Price"
))

# SMA
if show_sma:
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['SMA'],
        name="SMA",
        line=dict(width=2)
    ))

# EMA
if show_ema:
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['EMA'],
        name="EMA",
        line=dict(width=2)
    ))

# Volume bars
fig.add_trace(go.Bar(
    x=data.index,
    y=volume,
    name="Volume",
    yaxis="y2",
    opacity=0.3
))

# Layout
fig.update_layout(
    template="plotly_dark",
    height=650,
    title=f"{ticker} Price Chart",
    xaxis_rangeslider_visible=False,
    yaxis_title="Price",
    yaxis2=dict(
        overlaying='y',
        side='right',
        showgrid=False,
        title="Volume"
    )
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- RSI ----------------
st.subheader("📊 RSI Indicator")

fig_rsi = go.Figure()

fig_rsi.add_trace(go.Scatter(
    x=data.index,
    y=data['RSI'],
    name="RSI"
))

# Overbought/Oversold lines
fig_rsi.add_hline(y=70)
fig_rsi.add_hline(y=30)

fig_rsi.update_layout(
    template="plotly_dark",
    height=300
)

st.plotly_chart(fig_rsi, use_container_width=True)

# ---------------- SIGNAL ----------------
st.subheader("📢 Trading Signal")

rsi_last = float(data['RSI'].iloc[-1])

if rsi_last > 70:
    st.error("🔴 SELL Signal (Overbought)")
elif rsi_last < 30:
    st.success("🟢 BUY Signal (Oversold)")
else:
    st.info("🟡 HOLD")

# ---------------- TABLE ----------------
st.subheader("📄 Recent Data")
st.dataframe(data.tail(50))