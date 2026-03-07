# Program 12.9: Predictive Analytics for Marketing Campaign Effectiveness

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# -----------------------------
# Generate a realistic synthetic dataset
# -----------------------------
np.random.seed(42)

data = {
    'campaign_spend': np.random.randint(5000, 50000, 50),       # Campaign budget in $
    'customers_reached': np.random.randint(1000, 7000, 50),     # Number of customers reached
    'conversion_rate': np.round(np.random.uniform(0.02, 0.2, 50), 2),  # Conversion rates
}

# Simulate campaign effectiveness with added noise
data['campaign_effectiveness'] = (
    0.001 * data['campaign_spend'] + 
    0.005 * data['customers_reached'] + 
    100 * data['conversion_rate'] + 
    np.random.normal(0, 5, 50)  # Random noise
)

# Create DataFrame
df = pd.DataFrame(data)
print("Sample of Dataset:\n")
display(df.head())

# -----------------------------
# Features and Target
# -----------------------------
X = df[['campaign_spend', 'customers_reached', 'conversion_rate']]
y = df['campaign_effectiveness']

# -----------------------------
# Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -----------------------------
# Linear Regression Model
# -----------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# -----------------------------
# Model Evaluation
# -----------------------------
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"\nMean Squared Error: {mse:.4f}")
print(f"R-squared: {r2:.4f}")

# -----------------------------
# Plot: Actual vs Predicted
# -----------------------------
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, color='blue', alpha=0.7, label='Predicted Points')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color='red', linestyle='--', label='Ideal Fit')
plt.xlabel('Actual Campaign Effectiveness')
plt.ylabel('Predicted Campaign Effectiveness')
plt.title('Actual vs Predicted Campaign Effectiveness')
plt.legend()
plt.show()
