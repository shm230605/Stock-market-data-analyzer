def generate_signals(df):
    signals = []

    for i in range(1, len(df)):
        if df['SMA20'].iloc[i] > df['SMA50'].iloc[i] and df['SMA20'].iloc[i-1] <= df['SMA50'].iloc[i-1]:
            signals.append("BUY")
        elif df['SMA20'].iloc[i] < df['SMA50'].iloc[i] and df['SMA20'].iloc[i-1] >= df['SMA50'].iloc[i-1]:
            signals.append("SELL")
        else:
            signals.append("HOLD")

    df = df.iloc[1:]
    df['Signal_Label'] = signals
    return df