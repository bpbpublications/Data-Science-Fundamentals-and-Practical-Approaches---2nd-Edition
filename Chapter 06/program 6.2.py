# Program 6.2: Simple Logistic Regression

# Import libraries
import pandas as pd

# Column names for dataset
col_names = ['pregnant', 'glucose', 'bp', 'skin', 'insulin', 'bmi', 'pedigree', 'age', 'label']

# Load dataset
pima = pd.read_csv("pima-indians-diabetes.csv", header=None, names=col_names)
pima.head()

# Split X and y into training and testing sets
from sklearn.model_selection import train_test_split

X = pima.drop('label', axis=1)
y = pima['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

# Model development and prediction
from sklearn.linear_model import LogisticRegression

# Instantiate the model (default parameters)
logreg = LogisticRegression()

# Fit the model with data
logreg.fit(X_train, y_train)

# Predictions
y_pred = logreg.predict(X_test)

# Model evaluation using confusion matrix
from sklearn import metrics
cnf_matrix = metrics.confusion_matrix(y_test, y_pred)

cnf_matrix
