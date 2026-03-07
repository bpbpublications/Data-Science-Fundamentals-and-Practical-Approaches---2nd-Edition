Program 5.4: Principal Component Analysis (PCA) for the Iris dataset:
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import load_iris

# Load the Iris dataset
iris = load_iris()
data = iris.data
target = iris.target
target_names = iris.target_names

# Standardize the data
scaler = StandardScaler()
data_standardized = scaler.fit_transform(data)

# Apply PCA (reduce to 2 components)
pca = PCA(n_components=2)
pca_result = pca.fit_transform(data_standardized)

# Create a DataFrame for the transformed data
df_pca = pd.DataFrame(data=pca_result, columns=['Principal Component 1', 'Principal Component 2'])
# Add the target labels (species) to the DataFrame
df_pca['Species'] = [target_names[i] for i in target]

# Plot the results
plt.figure(figsize=(8, 6))
colors = ['r', 'g', 'b']  # Colors for the three species
for color, species in zip(colors, target_names):
    species_data = df_pca[df_pca['Species'] == species]
    plt.scatter(species_data['Principal Component 1'], species_data['Principal Component 2'], label=species, color=color)

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA of Iris Dataset')
plt.legend()
plt.grid(True)
plt.show()
