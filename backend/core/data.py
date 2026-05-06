import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker):
    df = yf.download(ticker, period="1y")
    df = df.dropna()
    return df