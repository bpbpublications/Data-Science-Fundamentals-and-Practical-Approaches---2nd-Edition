# Program 12.2: Candlestick Chart with Technical Indicators
import pandas as pd
import yfinance as yf
import cufflinks as cf
from plotly.offline import iplot, init_notebook_mode

# Initialize Plotly in notebook mode
init_notebook_mode(connected=True)
cf.go_offline()  # Enable offline mode for cufflinks

# Download Twitter stock data
df_twtr = yf.download('TWTR', start='2018-01-01', end='2018-12-31', progress=False, auto_adjust=True)

# Create a QuantFig object for candlestick chart
qf = cf.QuantFig(df_twtr, title="Twitter's Stock Price", legend='top', name='TWTR')

# Add trading volume
qf.add_volume()

# Add Simple Moving Average (SMA) and Exponential Moving Average (EMA)
qf.add_sma(periods=20, column='Close', color='red')
qf.add_ema(periods=20, color='green')

# Plot the chart
qf.iplot()
