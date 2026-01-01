import pandas as pd
import numpy as np
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.fetch_data import load_stock_data

def calculate_simple_returns(data):
    data = data.copy()
    data['Return'] = data['Close'].pct_change()
    data = data.dropna()
    return data

def calculate_log_returns(data):
    data = data.copy()
    data['Log_Return'] = np.log(data['Close'] / data['Close'].shift(1))
    data = data.dropna()
    return data

def calculate_return_statistics(returns):
    
    stats = {}
    
    # Basic statistics
    stats['mean'] = returns.mean()
    stats['std'] = returns.std()
    stats['min'] = returns.min()
    stats['max'] = returns.max()
    stats['median'] = returns.median()
    
    # Advanced statistics
    stats['skewness'] = returns.skew()
    stats['kurtosis'] = returns.kurtosis()
    
    # Annualized metrics (assuming 252 trading days per year)
    stats['annual_return'] = returns.mean() * 252
    stats['annual_volatility'] = returns.std() * np.sqrt(252)
    
    # Sharpe ratio (risk-adjusted return)
    # Assuming risk-free rate ≈ 0 for simplicity
    if stats['std'] != 0:
        stats['sharpe_ratio'] = (returns.mean() / returns.std()) * np.sqrt(252)
    else:
        stats['sharpe_ratio'] = 0
    
    # Win/loss statistics
    stats['positive_days'] = (returns > 0).sum()
    stats['negative_days'] = (returns < 0).sum()
    stats['win_rate'] = stats['positive_days'] / len(returns)
    
    return stats

def calculate_rolling_statistics(data, window=20):
    
    data = data.copy()
    
    # Rolling mean (average return over last N days)
    data[f'Rolling_Mean_{window}d'] = data['Return'].rolling(window=window).mean()
    
    # Rolling std (volatility over last N days)
    data[f'Rolling_Std_{window}d'] = data['Return'].rolling(window=window).std()
    
    # Rolling Sharpe ratio
    data[f'Rolling_Sharpe_{window}d'] = (
        data[f'Rolling_Mean_{window}d'] / data[f'Rolling_Std_{window}d']
    ) * np.sqrt(252)
    
    return data

