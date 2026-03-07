# Program 8.5: Python Code for running the SARIMA Model

from pandas import read_csv
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from math import sqrt
from sklearn.metrics import mean_squared_error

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
# Fit SARIMA Model
# ------------------------------------------------------
sarima_model = sm.tsa.SARIMAX(
    data,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 1)
)
sarima_fit = sarima_model.fit(disp=False)
print(sarima_fit.summary())

# ------------------------------------------------------
# Forecast using SARIMA Model
# ------------------------------------------------------
print("\nForecasting using SARIMA Model")
pred = sarima_fit.get_prediction(start='01/01/1986', end='31/12/1986')

ax = data['01/01/1986':'31/12/1986'].plot(label='Observed')
pred.predicted_mean.plot(ax=ax, label='Forecast', alpha=0.7, figsize=(18, 4))

ax.set_xlabel('Date')
ax.set_ylabel('Temperature')
plt.legend()
plt.show()

# ------------------------------------------------------
# Calculate Forecast Accuracy
# ------------------------------------------------------
forecasted = pred.predicted_mean
truth = data['01/01/1986':'31/12/1986']

mse = mean_squared_error(truth, forecasted)
rmse = sqrt(mse)

print("\nPrediction Accuracy:")
print(f"Mean Squared Error of Forecasted Data: {round(mse, 2)}")
print(f"Root Mean Squared Error of Forecasted Data: {round(rmse, 2)}")
