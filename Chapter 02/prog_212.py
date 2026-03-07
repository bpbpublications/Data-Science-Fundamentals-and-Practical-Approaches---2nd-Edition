#Program 2.12: Python Code for Univariate Feature Selection
import pandas as pd
import numpy as np
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import chi2

# load data
url = "diabetes.csv"
names = ['preg', 'plas', 'pres', 'skin', 'test', 'mass', 'pedi', 'age', 'class']
dataframe = pd.read_csv(url, names=names)

print("Displaying Score of Each Feature of the Diabetes Dataset")
print("---------------------------------------------------------")
print("Feature Names: ", dataframe.columns.values)

array = dataframe.values
X = array[:,0:8]
Y = array[:,8]

# feature selection
test = SelectKBest(score_func=chi2, k=4)
fit = test.fit(X, Y)

# summarize scores
np.set_printoptions(precision=3)
print("Score of each Feature : ", fit.scores_.round(2))
ind = np.argpartition(fit.scores_, -4)[-4:]
print("Index Values of Features Selected are :",ind)
                
# summarize selected features
features = fit.transform(X)
print("\n The Scores of Best Features Are : ")
print(features)
