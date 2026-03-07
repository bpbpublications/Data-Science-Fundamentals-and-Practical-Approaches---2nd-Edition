Program 5.3: Generalized Linear Model (GLM) to predict a binary outcome
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# Sample data
data = {
    'Age': [25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
    'Income': [30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000],
    'Outcome': [0, 0, 1, 0, 1, 0, 1, 1, 0, 1]  # Randomized Outcome variable
} 
df = pd.DataFrame(data)

# Define the independent variables (X) and dependent variable (y)
X = df[['Age', 'Income']]
y = df['Outcome']
# Add a constant to the independent variables matrix (for the intercept)
X = sm.add_constant(X)

# Fit the GLM model (logistic regression with logit link and binomial distribution)
glm_model = sm.GLM(y, X, family=sm.families.Binomial(), link=sm.families.links.logit())
result = glm_model.fit()

# Print the summary of the GLM results
summary = result.summary()
# Predict the probabilities using the fitted model
df['Predicted_Probability'] = result.predict(X)

# Plot the results: Predicted probabilities vs Age and Income
plt.figure(figsize=(10, 6))
# Plot Age vs Predicted Probability
plt.subplot(1, 2, 1)
plt.scatter(df['Age'], df['Predicted_Probability'], color='blue', label='Predicted Probability')
plt.xlabel('Age')
plt.ylabel('Predicted Probability')
plt.title('Age vs Predicted Probability')

# Plot Income vs Predicted Probability
plt.subplot(1, 2, 2)
plt.scatter(df['Income'], df['Predicted_Probability'], color='red', label='Predicted Probability')
plt.xlabel('Income')
plt.ylabel('Predicted Probability')
plt.title('Income vs Predicted Probability')
plt.tight_layout()
plt.show()
