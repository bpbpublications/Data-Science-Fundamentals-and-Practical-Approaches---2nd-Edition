#Program 8.6: Python Code for running the SVR Model
#Importing the libraries
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

#Importing the dataset
dataset = pd.read_csv('Position_Salaries.csv')
X = dataset.iloc[:,1:2].values.astype(float)
y = dataset.iloc[:,2:3].values.astype(float)

#Feature Scaling to Transform Values for Better Prediction 
sc_X = StandardScaler()
sc_y = StandardScaler()
X = sc_X.fit_transform(X)
y = sc_y.fit_transform(y.reshape(-1,1))
#Fitting the SVR Model to the dataset
regressor = SVR(kernel='rbf')
regressor.fit(X,y)

#Visualize the SVR Regression
plt.scatter(X, y, color='red')
plt.plot(X, regressor.predict(X), color='blue')
plt.title("SVR Regression")
plt.xlabel("Employee Levels")
plt.ylabel("Employee Salaries")
plt.show()

#Predicting a new result
y_pred = sc_y.inverse_transform((regressor.predict(sc_X.transform (np.array([[5.5]])))))
print('SVR Based Prediction')
print('For Level 5.5, result is : ', y_pred.round(2))
