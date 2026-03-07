#Program 3.18: Designing a Dendrogram
import pandas as pd
from matplotlib import pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage
#Load Dataset
df = pd.read_csv('mtcars.csv')
df = df.set_index('model')
del df.index.name
 # Calculate the distance between each sample
lk = linkage(df, 'ward')
 # Creata the dendrogram
dendrogram(lk, labels=df.index, orientation="right", color_threshold=200, above_threshold_color='black')
# Create a color palette with 3 color for the 3 possibilities
palette = plt.cm.get_cmap("Accent", 3)
 # transform the 'cyl' column in a categorical variable to put one color for each level
df['cyl']=pd.Categorical(df['cyl'])
color=df['cyl'].cat.codes
# Apply the right color to each label
ax = plt.gca()
xlbl = ax.get_ymajorticklabels()
plt.title("A Dendrogram of Cars")
num=-1
for l in xlbl:
    num=num+1
    val=color[num]
    l.set_color(palette(val))
