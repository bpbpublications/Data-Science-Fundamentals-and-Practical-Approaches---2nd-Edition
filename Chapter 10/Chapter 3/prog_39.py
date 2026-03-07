#Program 3.9: Designing a Box Plot
import pandas as pd
import matplotlib.pyplot as plt
#Create a Dataframe  
d={'Name':['John','Bob','Riha','Mary','Ria','Tom','Raj','Rahul','David','Andrew','Ajay','Teresa'],
'Maths':[62,47,55,74,31,55,85,63,42,27,71,55], 
'Physics': [55,42,68,70,21,66,78,74,52,40,67,75],
'Chemistry':[63,62,48,50,31,48,60,68,32,70,77,57]}      
#print the Dataframe  
df = pd.DataFrame(d)  
print(df)      
#Boxplot Representation of the Maths Column
df.boxplot(column=["Maths", "Physics", "Chemistry"],grid=True, figsize=(10,10))
plt.title("Marks Distribution in 3 Subjects")    
plt.text(x=0.53, y=df["Maths"].quantile(0.75), s="3rd Quartile")  
plt.text(x=0.65, y=df["Maths"].median(), s="Median")  
plt.text(x=0.53, y=df["Maths"].quantile(0.25), s="1st Quartile")  
plt.text(x=0.55, y=df["Maths"].min(), s="Min")
plt.text(x=0.55, y=df["Maths"].max(), s="Max")
plt.text(x=0.52, y=df["Maths"].quantile(0.50), s="IQR", rotation=90, size=15)
#Boxplot Representation of the Physics Column
plt.text(x=1.5, y=df["Physics"].quantile(0.75), s="3rd Quartile")  
plt.text(x=1.6, y=df["Physics"].median(), s="Median")  
plt.text(x=1.5, y=df["Physics"].quantile(0.25), s="1st Quartile")  
plt.text(x=1.65, y=df["Physics"].min(), s="Min")
plt.text(x=1.65, y=df["Physics"].max(), s="Max")
plt.text(x=1.45, y=df["Physics"].quantile(0.50), s="IQR", rotation=90, size=15)
#Boxplot Representation of the Chemistry Column
plt.text(x=2.5, y=df["Chemistry"].quantile(0.75), s="3rd Quartile")  
plt.text(x=2.65, y=df["Chemistry"].median(), s="Median")  
plt.text(x=2.5, y=df["Chemistry"].quantile(0.25), s="1st Quartile")  
plt.text(x=2.5, y=df["Chemistry"].min(), s="Min")
plt.text(x=2.5, y=df["Chemistry"].max(), s="Max")
plt.text(x=2.45, y=df["Chemistry"].quantile(0.50), s="IQR", rotation=90, size=15)    