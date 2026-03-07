# Program 12.9: Predictive Analytics for Marketing Campaign Effectiveness
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Generate a more realistic dataset with noise
np.random.seed(42)
data = {
    'campaign_spend': np.random.randint(5000, 50000, 50),  # Random values between 5000 and 50000
    'customers_reached': np.random.randint(1000, 7000, 50),  # Random values between 1000 and 7000
    'conversion_rate': np.round(np.random.uniform(0.02, 0.2, 50), 2),  # Random conversion rates
}

# Simulate campaign effectiveness with noise
data['campaign_effectiveness'] = (
    0.001 * data['campaign_spend'] + 
    0.005 * data['customers_reached'] + 
    100 * data['conversion_rate'] + 
    np.random.normal(0, 5, 50)  # Adding noise
)

# Create DataFrame
df = pd.DataFrame(data)
print(df.head())

# Independent variables
X = df[['campaign_spend', 'customers_reached', 'conversion_rate']]
# Dependent variable (target)
y = df['campaign_effectiveness']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# Initialize the Linear Regression model
model = LinearRegression()
# Train the model
model.fit(X_train, y_train)

# Predict on the test data
y_pred = model.predict(X_test)
# Evaluate model performance
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f'Mean Squared Error: {mse:.4f}')
print(f'R-squared: {r2:.4f}')

# Plot actual vs predicted values
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, color='blue', alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_pred), max(y_pred)], color='red', linestyle='--')
plt.xlabel('Actual Campaign Effectiveness')
plt.ylabel('Predicted Campaign Effectiveness')
plt.title('Actual vs Predicted Campaign Effectiveness')
plt.show()
