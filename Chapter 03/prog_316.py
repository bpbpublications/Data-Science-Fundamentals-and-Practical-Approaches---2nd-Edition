#Program 3.16: Designing a Heat Map 
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# Create a 5x5 matrix dataset
df = pd.DataFrame(np.random.random((5,5)), columns=["A","B","C","D","E"])
# plot heat map using a color palette
sns.heatmap(df, cmap="YlGnBu")
sns.heatmap(df, cmap="Blues")
plt.title("Heat Map of a 5x5 Matrix")
