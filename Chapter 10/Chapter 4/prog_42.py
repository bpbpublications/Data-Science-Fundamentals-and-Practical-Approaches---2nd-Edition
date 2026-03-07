#Program 4.2: Measures of Central Tendencies
#import python libraries  
import pandas as pd  
import scipy.stats as s

score={'Physics': [62,47,55,74,31,55,85,63,42,32,71,55], 'Maths' : [89,87,67,55,47,72,76,79,44,92,99,47]}
#print the DataFrame  
df=pd.DataFrame(score)
print(df)
# Arithmetic Mean of the Score Columns in DataFrame
print("\n\n Arithmetic Mean Values in the Distribution")
print("Score 1 ", s.tmean(df["Physics"]).round(2))
print("Score 2 ", s.tmean(df["Maths"]).round(2))
# Harmonic Mean of the Score Columns in DataFrame
print("\n Harmonic Values in the Distribution")
print("Score 1 ", s.hmean(df["Physics"]).round(2))
print("Score 2 ", s.hmean(df["Maths"]).round(2))
# Geometric Mean of the Score Columns in DataFrame
print("\n Geometric Values in the Distribution")  
print("Score 1 ", s.gmean(df["Physics"]).round(2))
print("Score 2 ", s.gmean(df["Maths"]).round(2))
# Median of the Score Columns in DataFrame
print("\n Median Values in the Distribution")  
print("Score 1 ", df["Physics"].median())
print("Score 2 ", df["Maths"].median())
# Mode of the Score Columns in DataFrame
print("\n Mode Values in the Distribution")  
print("Score 1 ", df["Physics"].mode())
print("Score 2 ", df["Maths"].mode())
