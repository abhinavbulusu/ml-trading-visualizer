import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Get the data
ticker = yf.Ticker("AAPL")
data = ticker.history(period="2y", interval="1d")

# METHOD 1: Manual calculation
# .shift(1) moves everything down one row, so we compare today vs yesterday
data['Previous_Close'] = data['Close'].shift(1)
data['Return_Manual'] = (data['Close'] - data['Previous_Close']) / data['Previous_Close']

# METHOD 2: Pandas shortcut (same result, cleaner code)
data['Return'] = data['Close'].pct_change()

# Look at results
print(data[['Close', 'Previous_Close', 'Return']].head(10))

# Remove the first row (it has NaN because no previous day)
data = data.dropna()

print(f"\nAverage daily return: {data['Return'].mean():.4%}")
print(f"Return std deviation: {data['Return'].std():.4%}")


# Create a figure with 3 subplots
fig, axes = plt.subplots(3, 1, figsize=(12, 10))

# PLOT 1: Price over time
axes[0].plot(data.index, data['Close'], color='blue', linewidth=1)
axes[0].set_title('Apple Stock Price Over Time', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Price ($)')
axes[0].grid(True, alpha=0.3)

# PLOT 2: Daily returns over time
axes[1].plot(data.index, data['Return'], color='green', linewidth=0.5, alpha=0.7)
axes[1].axhline(y=0, color='red', linestyle='--', linewidth=1)  # Zero line
axes[1].set_title('Daily Returns Over Time', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Return (%)')
axes[1].grid(True, alpha=0.3)

# PLOT 3: Distribution of returns (histogram)
axes[2].hist(data['Return'], bins=50, color='purple', alpha=0.7, edgecolor='black')
axes[2].axvline(x=0, color='red', linestyle='--', linewidth=2)  # Zero line
axes[2].set_title('Distribution of Returns', fontsize=14, fontweight='bold')
axes[2].set_xlabel('Return')
axes[2].set_ylabel('Frequency')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()