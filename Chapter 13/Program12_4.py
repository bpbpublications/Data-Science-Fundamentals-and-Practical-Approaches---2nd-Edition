# Program 12.4: Fraud Detection Analysis

# Import necessary packages
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, classification_report)

# Load the dataset
data = pd.read_csv('creditcard.csv')

# Display sample data
print("\nSAMPLE DATA:\n")
display(data.head())

# Count fraud and valid transactions
fraud = data[data['Class'] == 1]
valid = data[data['Class'] == 0]
outlier_fraction = len(fraud) / float(len(valid))

print("\nRESULTS RELATED TO FRAUD DETECTION:")
print(f"Fraud Cases: {len(fraud)}")
print(f"Valid Transactions: {len(valid)}")
print(f"Fraud Case Percentage: {round(outlier_fraction * 100, 4)}%")
print("\nDetails of fraudulent transactions:")
display(fraud['Amount'].describe())

# Correlation matrix visualization
corrmat = data.corr()
plt.figure(figsize=(12, 9))
sns.heatmap(corrmat, vmax=.8, square=True, annot=False)
plt.title("Correlation Matrix Heatmap")
plt.xlabel("Dataset Features")
plt.ylabel("Dataset Features")
plt.show()

# Preparing features (X) and target (Y)
X = data.drop(['Class'], axis=1)
Y = data['Class']

print("\nFeature matrix shape:", X.shape)
print("Target vector shape:", Y.shape)

# Convert to numpy arrays
xData = X.values
yData = Y.values

# Split into training and testing sets
xTrain, xTest, yTrain, yTest = train_test_split(
    xData, yData, test_size=0.2, random_state=42
)

# Build and train Random Forest Classifier
rfc = RandomForestClassifier(n_estimators=100, random_state=42)
rfc.fit(xTrain, yTrain)

# Prediction
yPred = rfc.predict(xTest)

# Evaluation
print("\nRandom Forest Classifier Performance:")

acc = accuracy_score(yTest, yPred)
prec = precision_score(yTest, yPred)
rec = recall_score(yTest, yPred)
f1 = f1_score(yTest, yPred)
cm = confusion_matrix(yTest, yPred)

print(f"Accuracy: {acc:.4f}")
print(f"Precision: {prec:.4f}")
print(f"Recall: {rec:.4f}")
print(f"F1-Score: {f1:.4f}")

print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(yTest, yPred))
