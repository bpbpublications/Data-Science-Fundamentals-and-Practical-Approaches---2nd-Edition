#Program 3.15: Designing a Violin Plot category-wise
import pandas as pd 
import seaborn as sns 
from matplotlib import pyplot as plt
#Creating Data
a = np.random.randint(3, size=200)
b = np.random.rand(200)
c = np.random.randint(2, size=200)
#Creating violin plots category-wise
fig, ax = plt.subplots(figsize =(7, 7)) 
ax = sns.violinplot(x=a, y=b, hue=c, inner="quartile")
plt.title("Violin Plots based on Categories")
