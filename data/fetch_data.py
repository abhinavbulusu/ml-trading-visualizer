import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker, period = "2y", interval = "1d", save = True):
    stock = yf.Ticker(ticker)
    data = stock.history(period = period, interval = interval)

    if data.empty:
        raise ValueError("No data found for {ticker}")
    
    print(f"✓ Downloaded {len(data)} rows for {ticker}")
    print(f"Date range: {data.index[0]} to {data.index[-1]}")

    if save:
        os.makedirs('data', exist_ok=True)
        filename = f"data/{ticker.replace('-','_')}_{period}_{interval}.csv"
        data.to_csv(filename)
        print(f" Saved to {filename}")
    return data

def load_stock_data (ticker, period = "2y", interval = "1d"):
    filename = f"data/{ticker.replace('-','_')}_{period}_{interval}.csv"
    if os.path.exists(filename):
        print("Loading exisiting data from {filename}")

        data = pd.read_csv(filename, index_col = 0, parse_dates = True)
        print(f"Loaded {len(data)} rows")
        return data
    else:
        print(f"No cached data found. Fetching fresh data")
        return fetch_stock_data(ticker = ticker, period = period, interval=interval, save = True)
    
def get_data_summary(data):
    """
    Print a nice summary of the dataset.
    
    Parameters:
    -----------
    data : pd.DataFrame
        Stock data
    """
    
    print("\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    
    # Basic info
    print(f"\nRows: {data.shape[0]}, Columns: {data.shape[1]}")
    print(f"Date range: {data.index[0].date()} to {data.index[-1].date()}")
    print(f"Columns: {', '.join(data.columns)}")
    
    # Price statistics
    print("\n" + "-"*60)
    print("CLOSE PRICE STATISTICS")
    print("-"*60)
    print(data['Close'].describe())
    
    # Show first few rows
    print("\n" + "-"*60)
    print("FIRST 5 ROWS")
    print("-"*60)
    print(data.head())
    
    # Show last few rows
    print("\n" + "-"*60)
    print("LAST 5 ROWS")
    print("-"*60)
    print(data.tail())

if __name__ == "__main__":
    print("Testing data fetching module...\n")
    
    # Test 1: Fetch and save
    print("TEST 1: Fetching fresh data")
    print("-" * 60)
    data = fetch_stock_data("AAPL", period="1y", interval="1d")
    get_data_summary(data)
    
    print("\n\n")
    
    # Test 2: Load from cache
    print("TEST 2: Loading from cached file")
    print("-" * 60)
    data2 = load_stock_data("AAPL", period="1y", interval="1d")
    
    print("\n\n")
    
    # Test 3: Different ticker
    print("TEST 3: Fetching different ticker")
    print("-" * 60)
    btc_data = fetch_stock_data("BTC-USD", period="6mo", interval="1d")
    print(f"\nBitcoin price range: ${btc_data['Close'].min():.2f} to ${btc_data['Close'].max():.2f}")