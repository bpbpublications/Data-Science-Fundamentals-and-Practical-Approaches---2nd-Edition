#Program 4.3: Measures of Position and Dispersion
#import python libraries
import pandas as pd
from scipy.stats import iqr
import matplotlib.pyplot as plt

#Create a Dataframe  
d={'Name':['John','Bobby','Rihana','Madonna','Rocky','Subham','Rishab','Rahul','David','Andrew',  'Ajay','Teresa'], 'Score1':[62,47,55,74,31,55,85,63,42,32,71,55]}
#print the Dataframe 
df = pd.DataFrame(d)  

#Percentile Rank of the Score1 Column in DataFrame
df['Percentile_rank']=df.Score1.rank(pct=True)
print("\n Values of Percentile Rank in the Distribution")
print("-------------------------------------------------")
print(df)
print("\n Measures of Dispersion and Position in the Distribution")
print("--------------------------------------------------------------")
#Range of the Score1 Column in Dataframe
r=max(df["Score1"]) - min(df["Score1"])
print("\n Value of Range in the Distribution = ", r)
#Standard Deviation of the Score1 Column in DataFrame
s=round(df["Score1"].std(),3)
print("Value of Standard Deviation in the Distribution = ", s)  
#Variance of the Score Column1 in DataFrame
v=round(df["Score1"].var(),3)
print("Value of Variance in the Distribution = ", v)
#Interquartile Range of the Score1 Column in DataFrame
i = iqr(df["Score1"])
print("Value of Interquartile Range in the Distribution = ", i)

#Boxplot Representation of the Score1 Column
print("\n Boxplot Representation of the Score1 Column")
print("------------------------------------------------");
df.boxplot(column=["Score1"],grid=True, figsize=(7,7))  
plt.text(x=0.75, y=df["Score1"].quantile(0.75), s="3rd Quartile")  
plt.text(x=0.75, y=df["Score1"].median(), s="Median")  
plt.text(x=0.75, y=df["Score1"].quantile(0.25), s="1st Quartile")  
plt.text(x=0.75, y=df["Score1"].min(), s="Min")
plt.text(x=0.75, y=df["Score1"].max(), s="Max")
plt.text(x=0.6, y=df["Score1"].quantile(0.50), s="IQR", rotation=90, size=15)
