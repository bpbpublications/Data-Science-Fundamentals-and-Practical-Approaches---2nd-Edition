# Program 12.1: (ret.py) Computing Simple and Logarithmic Returns
import pandas as pd
import numpy as np
import yfinance as yf

# Download Apple stock data from Yahoo Finance
df_apple = yf.download('AAPL', start='2000-01-01', end='2010-12-31', progress=True)

# Retain only the Adjusted Close column
df = df_apple[['Adj Close']].copy()
df.rename(columns={'Adj Close': 'adj_close'}, inplace=True)

# Compute Simple Returns
df['simple_rtn'] = df['adj_close'].pct_change()

# Compute Logarithmic Returns
df['log_rtn'] = np.log(df['adj_close'] / df['adj_close'].shift(1))

# Display first 5 rows
print(df.head())
