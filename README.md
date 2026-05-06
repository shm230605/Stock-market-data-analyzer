## 📊 Stock Market Analyzer

🚀 A full-stack Stock Market Analytics Platform built with Python, Streamlit, FastAPI, and Next.js.
It provides real-time stock data, technical indicators, and trading signals using financial analysis tools.

## ✨ Features
```
📈 Live stock price tracking (Yahoo Finance API)
📊 Interactive candlestick charts (Plotly)
📉 Technical indicators (SMA, EMA, RSI)
📢 Buy / Sell / Hold signals
⚡ Real-time stock analysis dashboard
🖥️ Streamlit UI for quick analytics
🌐 Full-stack architecture (Backend + Frontend)
```
## 🏗️ Project Architecture

```
stock-market-analyzer/
│
├── backend/
│   ├── api/
│   │   └── app.py
│   │
│   ├── core/
│   │   ├── data.py
│   │   ├── indicators.py
│   │   ├── signals.py
│   │   └── metrics.py
│   │
│   ├── requirements.txt
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx
│   │   └── layout.tsx
│   │
│   ├── components/
│   │   ├── Sidebar.tsx
│   │   ├── Chart.tsx
│   │   ├── Metrics.tsx
│   │   └── Header.tsx
│   │
│   ├── styles/
│   │   └── globals.css
│   │
│   ├── package.json
│
├── streamlit_app/
│   └── app.py
│
└── README.md
```

## ⚙️ Tech Stack
```
🟢 Python (Data Processing & Backend Logic)
⚡ FastAPI (REST API)
📊 Streamlit (Dashboard UI)
📈 Plotly (Data Visualization)
📉 TA-Lib / ta (Technical Indicators)
🌐 Next.js (Frontend)
📦 Pandas & NumPy (Data Handling)
💹 yFinance (Stock Data API)
```

## 📊 Dashboard Preview
```
📈 Candlestick chart with SMA & EMA
📉 RSI indicator with overbought/oversold zones
📢 Auto-generated trading signals
💰 Real-time stock metrics (Price, High, Low, Volume)
```
## 🧠 Trading Signals Logic
```
🟢 BUY → RSI < 30 (Oversold market)
🔴 SELL → RSI > 70 (Overbought market)
🟡 HOLD → Neutral market conditions
```
## 📌 Example Use Cases
```
📊 Track stock performance
📈 Analyze market trends
🧠 Learn technical analysis
💼 Build trading strategies
🚀 Portfolio/project showcase
```
## 🔥 Future Improvements
```
🤖 AI-based price prediction (LSTM / ML models)
📰 News sentiment analysis
⚡ Real-time WebSocket updates
📱 Mobile responsive UI
☁️ Cloud deployment (AWS / Vercel / Render)
```
## 👨‍💻 Author

Shresthaa Maiti
