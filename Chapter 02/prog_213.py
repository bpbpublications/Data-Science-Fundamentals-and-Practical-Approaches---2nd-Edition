#Program 2.13: Python Code for Step Forward Selection for Attribute Selection
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score as acc
from mlxtend.feature_selection import SequentialFeatureSelector as sfs

# Read data
df = pd.read_csv('winequality-white.csv', sep=';')
print('\nTHE WINE QUALITY DATASET - Displaying First Five Records')
print('---------------------------------------------------------')
print(df.head(5))

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    df.values[:,:-1], df.values[:,-1:], test_size=0.25, random_state=42)
y_train = y_train.ravel()
y_test = y_test.ravel()

print('\n DATASET DIVIDED INTO TRAINING AND TESTING SETS')
print(' ------------------------------------------------')
print('Training dataset shape :', X_train.shape, y_train.shape)
print('Testing dataset shape  :', X_test.shape, y_test.shape)

# Build RF classifier to use in feature selection
clf = RandomForestClassifier(n_estimators=100, n_jobs=-1)

# Build step forward feature selection
sfs1 = sfs(clf, k_features=5, forward=True, floating=False, verbose=2, scoring='accuracy', cv=5)

# Perform SFFS
sfs1 = sfs1.fit(X_train, y_train)
#Features Chosen
fc = list(sfs1.k_feature_idx_)
print("\n\n FEATURES CHOSEN ARE", fc)

#Build a model with selected features
clf = RandomForestClassifier(n_estimators=1000, random_state=42, max_depth=4)
clf.fit(X_train[:, fc], y_train)
y_train_pred = clf.predict(X_train[:, fc])
y_test_pred = clf.predict(X_test[:, fc])
print('\ACCURACY CALCULATION OF TRAINING AND TESTING SETS')
print(' -----------------------------------------------------')
print('Training accuracy on selected features: %.3f' %acc(y_train, y_train_pred))
print('Testing accuracy on selected features: %.3f' % acc(y_test, y_test_pred))
