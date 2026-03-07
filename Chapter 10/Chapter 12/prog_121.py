#Program 12.1: (ret.py) Computing log and simple return.
import pandas as pd
import numpy as np
import yfinance as yf

df_apple=yf.download('AAPL', start='2000-01-01', end='2010-12-31', progress=True)
df=df_apple.loc[:,['Adj Close']] #this retains only the adjusted close coloumn data only
df.rename(columns={'Adj Close':'adj_close'}, inplace=True)
df['simple_rtn']=df.adj_close.pct_change() #computes the simple return
df['log_rtn'] = np.log(df.adj_close/df.adj_close.shift(1)) #computes the logarithmic return
