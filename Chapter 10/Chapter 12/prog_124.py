# Program 12.4: Fraud Detection Analysis
# import packages 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

# Load the dataset from the csv file 
data = pd.read_csv('creditcard.csv')

# Display the Sample Data");
print("\n SAMPLE DATA \n", data.head())

# Determine number of fraud cases in dataset 
fraud = data[data['Class'] == 1] 
valid = data[data['Class'] == 0] 
outlierFraction = len(fraud)/float(len(valid)) 
print("\n RESULTS RELATED TO FRAUD DETECTION ")
print('Fraud Cases: {}'.format(len(data[data['Class'] == 1]))) 
print('Valid Transactions: {}'.format(len(data[data['Class'] == 0]))) 
print("Fraud Case Percentage : ",round(outlierFraction,4)) 
print("Various details of the fraudulent transaction") 
print(fraud.Amount.describe())

# Displaying Correlation matrix 
corrmat = data.corr() 
fig = plt.figure(figsize = (12, 9)) 
an = sns.heatmap(corrmat, vmax = .8, square = True) 
an.set_title('Displaying Heat Map to show Correlation Matrix \n')
an.set_xlabel('Dataset Features')
an.set_ylabel('Dataset Features')
plt.show()

# dividing the X and the Y from the dataset 
X = data.drop(['Class'], axis = 1) 
Y = data["Class"] 
print(X.shape) 
print(Y.shape) 
# getting the values for the processing  
xData = X.values 
yData = Y.values 

# Using Skicit-learn to split data into training and testing sets 
from sklearn.model_selection import train_test_split 
# Split the data into training and testing sets 
xTrain, xTest, yTrain, yTest = train_test_split( 
        xData, yData, test_size = 0.2, random_state = 42) 

# Building the Random Forest Classifier 
from sklearn.ensemble import RandomForestClassifier 
# random forest model creation 
rfc = RandomForestClassifier() 
rfc.fit(xTrain, yTrain) 

# prediction 
yPred = rfc.predict(xTest) 

# Evaluating the classifier 
from sklearn.metrics import classification_report, accuracy_score  
from sklearn.metrics import precision_score, recall_score 
from sklearn.metrics import f1_score, matthews_corrcoef 
from sklearn.metrics import confusion_matrix 
  
n_outliers = len(fraud) 
n_errors = (yPred != yTest).sum() 
print("The model used is Random Forest classifier") 
  
acc = accuracy_score(yTest, yPred) 
print("The accuracy is {}".format(acc)) 

prec = precision_score(yTest, yPred) 
print("The precision is {}".format(prec)) 
  
rec = recall_score(yTest, yPred) 
print("The recall is {}".format(rec)) 
f1 = f1_score(yTest, yPred) 
print("The F1-Score is {}".format(f1)) 
