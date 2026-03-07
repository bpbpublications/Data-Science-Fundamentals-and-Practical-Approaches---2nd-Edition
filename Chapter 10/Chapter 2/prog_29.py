#Program 2.9: Python Code for performing Data Integration
#Importing Libraries
import pandas as pd
import numpy as np

#Creating Sample Data from Multiple Sources
# Sample data source 1
data1 = {
    'ID': [1, 2, 3, 4, 5],
    'Value_A': [10, 20, 30, 40, 50],
    'Value_B': [15, 25, 35, 45, 55]
}
df1 = pd.DataFrame(data1)

# Sample data source 2
data2 = {
    'ID': [4, 5, 6, 7, 8],
    'Value_A': [40, 50, 60, 70, 80],
    'Value_C': [100, 110, 120, 130, 140]
}
df2 = pd.DataFrame(data2)

# Merging data on 'ID' column
merged_df = pd.merge(df1, df2, on='ID', how='outer')
print("Merged Data:")
print(merged_df)

# Calculate correlation matrix to Handle Redundancy
correlation_matrix = merged_df.corr()
# Detect redundancy (high correlation)
redundant_pairs = []
threshold = 0.9  # Correlation threshold for redundancy
for i in range(len(correlation_matrix.columns)):
    for j in range(i):
        if abs(correlation_matrix.iloc[i, j]) > threshold:
            redundant_pairs.append((correlation_matrix.columns[i], correlation_matrix.columns[j]))
print("Redundant Pairs (correlation > 0.9):")
print(redundant_pairs)

# Remove one of the columns from each redundant pair
for pair in redundant_pairs:
    col_to_remove = pair[1]  # Removing the second column in the pair
    if col_to_remove in merged_df.columns:
        merged_df.drop(columns=[col_to_remove], inplace=True)

print("Data After Removing Redundancies:")
print(merged_df)
