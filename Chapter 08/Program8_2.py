# Program 8.2: Python Code for Plotting ACF and PACF for the first 30 Lags

from pandas import read_csv
from matplotlib import pyplot
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# ------------------------------------------------------
# Load Dataset and Display First 5 Records
# ------------------------------------------------------
print("\nFive Records of the Daily Minimum Temperatures Dataset")
data = read_csv('daily-minimum-temperatures.csv', header=0, index_col=0)
print(data.head(5))

# ------------------------------------------------------
# Plotting the Entire Dataset
# ------------------------------------------------------
print("\nPlotting the Entire Dataset")
data.plot(grid=True)
pyplot.show()

# ------------------------------------------------------
# Autocorrelation for Entire Dataset
# ------------------------------------------------------
print("\nAutocorrelation for the Entire Dataset")
plot_acf(data)
pyplot.show()

# ------------------------------------------------------
# Autocorrelation for First 30 Lags
# ------------------------------------------------------
print("\nAutocorrelation for the First 30 Lags")
plot_acf(data, lags=30)
pyplot.xlabel("Lag")
pyplot.ylabel("ACF")
pyplot.show()

# ------------------------------------------------------
# Partial Autocorrelation for First 30 Lags
# ------------------------------------------------------
print("\nPartial Autocorrelation for the First 30 Lags")
plot_pacf(data, lags=30)
pyplot.xlabel("Lag")
pyplot.ylabel("PACF")
pyplot.show()
