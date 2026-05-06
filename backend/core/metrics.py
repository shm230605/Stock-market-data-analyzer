import numpy as np

def calculate_metrics(df):
    returns = df['Return']

    sharpe = (returns.mean() / returns.std()) * np.sqrt(252)

    cumulative = (1 + returns).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak

    return {
        "sharpe": float(sharpe),
        "max_drawdown": float(drawdown.min()),
        "volatility": float(returns.std() * np.sqrt(252)),
        "win_rate": float((returns > 0).mean())
    }