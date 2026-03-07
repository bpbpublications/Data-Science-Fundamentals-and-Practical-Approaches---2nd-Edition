# Program 8.1: Time-Series Seasonal Decomposition

from pandas import read_csv
import statsmodels.api as sm
import matplotlib.pyplot as plt
from pylab import rcParams

# -----------------------------
# Load Airline Passengers Dataset
# -----------------------------
series = read_csv(
    'AirPassengers.csv',
    header=0,
    index_col=0,
    parse_dates=True
)

print("\nFive Records of the Airline Passengers Dataset:")
print(series.head(5))

# -----------------------------
# Additive Decomposition
# -----------------------------
rcParams['figure.figsize'] = (10, 6)

print("\nAdditive Time Series Decomposition")
additive_decomposition = sm.tsa.seasonal_decompose(series, model='additive')
fig = additive_decomposition.plot()
plt.show()

# -----------------------------
# Multiplicative Decomposition
# -----------------------------
print("\nMultiplicative Time Series Decomposition")
multiplicative_decomposition = sm.tsa.seasonal_decompose(series, model='multiplicative')
fig = multiplicative_decomposition.plot()
plt.show()
