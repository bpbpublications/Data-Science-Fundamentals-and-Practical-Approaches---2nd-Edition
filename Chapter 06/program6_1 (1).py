# Program 6.1: Linear Regression (Reframed & Updated)

# Import libraries
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# ----------------------------------------------------------
# 1. Load Dataset
# ----------------------------------------------------------
dataset = pd.read_csv("Salary_Data.csv")
print("\nDataset:\n", dataset.head())

# Separate independent & dependent variables
X = dataset[['YearsExperience']].values
y = dataset[['Salary']].values

# ----------------------------------------------------------
# 2. Split into Training and Testing Sets
# ----------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=0
)

# ----------------------------------------------------------
# 3. Train Linear Regression Model
# ----------------------------------------------------------
regressor = LinearRegression()
regressor.fit(X_train, y_train)

# Predict values
y_pred = regressor.predict(X_test)

# ----------------------------------------------------------
# 4. Model Evaluation
# ----------------------------------------------------------
print("\nVariance (R²) Score: {:.2f}".format(r2_score(y_test, y_pred)))

# ----------------------------------------------------------
# 5. Visualization
# ----------------------------------------------------------

# Training Set Visualization
plt.scatter(X_train, y_train, color="red")
plt.plot(X_train, regressor.predict(X_train), color="blue")
plt.title("Salary vs Years of Experience (Training Set)")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()

# Test Set Visualization
plt.scatter(X_test, y_test, color="red")
plt.plot(X_train, regressor.predict(X_train), color="blue")
plt.title("Salary vs Years of Experience (Test Set)")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()

# ----------------------------------------------------------
# 6. Predict New Value
# ----------------------------------------------------------
new_value = [[13.5]]
predicted_salary = regressor.predict(new_value)

print("\nLinear Regression Prediction")
print("Given Years of Experience = 13.5")
print("Predicted Salary =", predicted_salary.round(2))
