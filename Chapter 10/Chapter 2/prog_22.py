#Program 2.2: Python Code for Filling Missing Values 
# import the pandas library
import pandas as pd
import numpy as np

#Creating a DataFrame with Missing Values
df = pd.DataFrame(np.random.randn(5, 3), index=['a', 'c', 'e', 'f', 'h'], columns=['C1', 'C2', 'C3'])
df = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
print("\n\n Data with Missing Values")
print(df)

#Method 1a - Filling Every Missing Values with the Previous Value
print("\n\n Every Missing Values Replaced with the Previous Value")
print("----------------------------------------------------------")
df1=df.fillna(method="ffill")
print(df1)

#Method 1b - Filling Every Missing Values with the Next value
print("\n\n Every Missing Values Replaced with the Next Value")
print("----------------------------------------------------------")
df2=df.fillna(method="bfill")
print(df2)
