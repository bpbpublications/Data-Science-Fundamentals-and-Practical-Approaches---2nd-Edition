#Program 2.3: Python Code for Filling Missing Values with Interpolation Method
# import the pandas library
import pandas as pd
import numpy as np

#Creating a DataFrame with Missing Values
df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f', 'h'], columns=['C1', 'C2', 'C3'])
df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
print("\n\n Data with Missing Values")
print(df)

#Interpolation Method for Filling Every Missing Values 
print("\n\n Filling Missing Values with Interpolation Method:")
print("--------------------------------------------------------")
df_new=df.interpolate()
print(df_new)
