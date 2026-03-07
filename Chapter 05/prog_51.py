#Program 5.1: Monte Carlo Simulation for Stock Price Prediction  
import numpy as np
import matplotlib.pyplot as plt

# Parameters for simulation
S0 = 100  # Initial stock price
mu = 0.05  # Expected return (5% annual return)
sigma = 0.2  # Volatility (20% annual standard deviation)
T = 1  # Time period in years
N = 252  # Number of time steps (trading days in a year)
M = 1000  # Number of simulation paths

# Time increment
dt = T / N

# Simulating M stock price paths
S = np.zeros((N, M))
S[0] = S0
for t in range(1, N):
    Z = np.random.standard_normal(M)  # Random normal values
    S[t] = S[t - 1] * np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)

# Plotting the simulated stock price paths
plt.figure(figsize=(10, 5))
plt.plot(S[:, :50], lw=1)  # Plot only 50 paths for clarity
plt.title("Monte Carlo Simulated Stock Price Paths")
plt.xlabel("Days")
plt.ylabel("Stock Price")
plt.show()

# Expected future price and confidence interval
final_prices = S[-1]
mean_price = np.mean(final_prices)
conf_int = np.percentile(final_prices, [2.5, 97.5])

print(f"Expected stock price after {T} year(s): {mean_price:.2f}")
print(f"95% Confidence Interval: {conf_int[0]:.2f} to {conf_int[1]:.2f}")
