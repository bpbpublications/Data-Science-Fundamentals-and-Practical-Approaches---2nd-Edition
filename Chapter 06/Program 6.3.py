# Program 6.3 : Support Vector Machine

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

# Generate sample data
X, Y = make_blobs(n_samples=500, centers=2, random_state=0, cluster_std=0.40)

# Plotting scatter
plt.scatter(X[:, 0], X[:, 1], c=Y, s=50, cmap='spring')  # s = size of data points
plt.show()
