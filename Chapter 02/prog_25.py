#Program 2.5: Python Code for Smoothing Noisy Data using Linear Regression
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Generate sample data
np.random.seed(0)
x = np.linspace(0, 10, 50)
y = 2 * x + 1 + np.random.normal(0, 1, 50)  # Linear relation with noise
# Fit linear regression model
x = x.reshape(-1, 1)
model = LinearRegression()
model.fit(x, y)
y_pred = model.predict(x)

# Plot original data and regression line
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.scatter(x, y, color='blue', label='Noisy Data')
plt.plot(x, y_pred, color='red', label='Linear Regression')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()

# Plot smoothed data 
plt.subplot(1, 2, 2) 
plt.scatter(x, y_pred, color='green', label='Smoothed Data') 
plt.xlabel('X') 
plt.ylabel('Y') 
plt.title('Smoothed Data') 
plt.legend() 
plt.tight_layout()
plt.show()
