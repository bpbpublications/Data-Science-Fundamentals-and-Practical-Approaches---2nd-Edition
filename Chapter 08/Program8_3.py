# Program 8.3: Python Code for running the ARMA Model

from pandas import read_csv
import matplotlib.pyplot as plt
import statsmodels.api as sm

# ------------------------------------------------------
# Reading and Displaying the Dataset
# ------------------------------------------------------
data = read_csv('daily-minimum-temperatures.csv', header=0, index_col=0, parse_dates=True)

print("\nFive Records of the Daily Minimum Temperatures Dataset")
print(data.head(5))

# ------------------------------------------------------
# Fit the ARMA Model
# (Using ARMA from statsmodels.tsa, older syntax preserved)
# ------------------------------------------------------
arma_mod20 = sm.tsa.ARMA(data, order=(2, 1)).fit(disp=False)
print(arma_mod20.summary())

# ------------------------------------------------------
# Plotting the Entire Dataset
# ------------------------------------------------------
print("\nPlotting the Entire Dataset")
data.plot(figsize=(12, 8))
plt.show()

# ------------------------------------------------------
# Plotting ACF and PACF
# ------------------------------------------------------
fig = plt.figure(figsize=(12, 8))

ax1 = fig.add_subplot(211)
sm.graphics.tsa.plot_acf(data.values.squeeze(), lags=40, ax=ax1)

ax2 = fig.add_subplot(212)
sm.graphics.tsa.plot_pacf(data.values.squeeze(), lags=40, ax=ax2)

plt.show()

# ------------------------------------------------------
# Forecasting using ARMA Model
# ------------------------------------------------------
print("\nForecasting using ARMA Model")
arma_mod20.plot_predict(start='01/01/1982', end='01/10/1982')

plt.show()
