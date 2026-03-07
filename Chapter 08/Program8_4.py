# Program 8.4: Python Code for running the ARIMA Model

from pandas import read_csv
import matplotlib.pyplot as plt
import statsmodels.api as sm

# ------------------------------------------------------
# Load and Display Dataset
# ------------------------------------------------------
data = read_csv('daily-minimum-temperatures.csv', header=0, index_col=0, parse_dates=True)
print("\nFive Records of the Daily Minimum Temperatures Dataset")
print(data.head(5))

# ------------------------------------------------------
# Plot ACF and PACF
# ------------------------------------------------------
fig = plt.figure(figsize=(12, 8))

ax1 = fig.add_subplot(211)
sm.graphics.tsa.plot_acf(data.values.squeeze(), lags=50, ax=ax1)

ax2 = fig.add_subplot(212)
sm.graphics.tsa.plot_pacf(data.values.squeeze(), lags=50, ax=ax2)

plt.show()

# ------------------------------------------------------
# Fit the ARIMA Model
# ------------------------------------------------------
arima_model = sm.tsa.ARIMA(data, order=(1, 1, 1)).fit(disp=False)
print(arima_model.summary())

# ------------------------------------------------------
# Forecast using ARIMA Model
# ------------------------------------------------------
print("\nForecasting using ARIMA Model")
arima_model.plot_predict(start='01/01/1984', end='01/12/1984')
plt.show()
