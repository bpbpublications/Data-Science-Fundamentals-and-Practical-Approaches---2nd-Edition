#Program 2.11: Python Code for Data Transformation using Encoding
import pandas as pd
from sklearn import preprocessing

#Create a Dataframe  
d={'Name':['John','Bobby','Rihana','Madonna','Rocky','Subham','Rishab','Shreya','David','Andrew'],
'Gender':['Male','Female','Female','Female','Male','Male','Male','Female','Male','Male']}
df = pd.DataFrame(d) 
print(df)

#Method of Label Encoding
print("\n LABEL ENCODING")
print("------------------")

print("\n Gender Encoding - Male : 0, Female - 1")
label_encoder = preprocessing.LabelEncoder() 

# Encode labels  
df['Gender']= label_encoder.fit_transform(df['Gender']) 
print("Distinct Coded Gender Values : ", df['Gender'].unique())
print("\n", df)

#Create another Dataframe  
d={'Name':['Carrot','Brinjal','Potato','Brinjal','Radish','Carrot','Brinjal','Potato','Tomato','Carrot']}
df = pd.DataFrame(d)
print("\n ONE HOT ENCODING") 
print("---------------------")
print("\n", df)

# Instantiate: # encode labels with value between 0 and n_classes-1.
le = preprocessing.LabelEncoder()
# Fit and Transform: use df.apply() to apply le.fit_transform to all columns
y = df.apply(le.fit_transform)

# 1. INSTANTIATE
enc = preprocessing.OneHotEncoder()
# 2. FIT
enc.fit(y)
# 3. Transform
onehotlabels = enc.transform(y).toarray()
print("\n", onehotlabels)
