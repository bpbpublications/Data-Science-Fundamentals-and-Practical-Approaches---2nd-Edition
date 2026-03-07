# Program 8.7: Python Code for running the MLP Model used in ANN

import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error

plt.style.use('seaborn-poster')

# ------------------------------------------------------
# Generate Random Dataset
# ------------------------------------------------------
np.random.seed(0)
x = 10 * np.random.rand(100)

def model(x, sigma=0.3):
    """Synthetic function with slow + fast oscillations and noise."""
    fast_oscillation = np.sin(5 * x)
    slow_oscillation = np.sin(0.5 * x)
    noise = sigma * np.random.randn(len(x))
    return slow_oscillation + fast_oscillation + noise

# Generate target values
y = model(x)

# Plot the original dataset
plt.figure(figsize=(8, 6))
plt.errorbar(x, y, 0.3, fmt='o')
plt.title("Original Dataset with Noise")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

# ------------------------------------------------------
# Fit MLP Regressor (ANN)
# ------------------------------------------------------
mlp = MLPRegressor(
    hidden_layer_sizes=(200, 200, 200),
    max_iter=2000,
    solver='lbfgs',
    alpha=0.01,
    activation='tanh',
    random_state=8
)

# Generate dense points for predictions
xfit = np.linspace(0, 10, 1000)
yfit = mlp.fit(x[:, None], y).predict(xfit[:, None])
ytrue = model(xfit, sigma=0)

# ------------------------------------------------------
# Plot Predicted vs True Values
# ------------------------------------------------------
plt.figure(figsize=(8, 6))
plt.errorbar(x, y, 0.3, fmt='o', label='Noisy Data')
plt.plot(xfit, yfit, '-r', label='Predicted', zorder=10)
plt.plot(xfit, ytrue, '-k', alpha=0.5, label='True Model', zorder=10)
plt.title("MLP Regression: Predicted vs True Model")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

# ------------------------------------------------------
# Evaluate Prediction
# ------------------------------------------------------
mse = mean_squared_error(ytrue, yfit)
print("Error Estimation")
print(f"Mean Squared Error: {mse:.4f}")
