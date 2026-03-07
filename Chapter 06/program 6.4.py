# Program: Naive Bayes Classifier

# Assigning features and label variables
weather = ['Sunny', 'Sunny', 'Overcast', 'Rainy', 'Rainy', 'Rainy', 
           'Overcast', 'Sunny', 'Sunny', 'Rainy', 'Sunny', 'Overcast', 
           'Overcast', 'Rainy']

temp = ['Hot', 'Hot', 'Hot', 'Mild', 'Cool', 'Cool', 
        'Cool', 'Mild', 'Cool', 'Mild', 'Mild', 'Mild', 
        'Hot', 'Mild']

play = ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 
        'Yes', 'No', 'Yes', 'Yes', 'Yes', 'Yes', 
        'Yes', 'No']

# Label encoding strings to numeric values
from sklearn import preprocessing

le = preprocessing.LabelEncoder()

# Encoding weather feature
weather_encoded = le.fit_transform(weather)
print("Weather Encoded:", weather_encoded)

# Encoding temperature feature
temp_encoded = le.fit_transform(temp)
print("Temp:", temp_encoded)

# Encoding target variable play
label = le.fit_transform(play)
print("Play:", label)

# Combining weather and temp into a single list of tuples
import numpy as np
features = list(zip(weather_encoded, temp_encoded))
print("Features:", features)

# Import Gaussian Naive Bayes model
from sklearn.naive_bayes import GaussianNB

# Create a Gaussian Classifier
model = GaussianNB()

# Train the model using the training sets
model.fit(features, label)

# Predict Output
predicted = model.predict([[0, 2]])   # Example: 0 = Overcast, 2 = Mild
print("Predicted Value:", predicted)
