#Program 3.19: Designing a Radar Chart
import matplotlib.pyplot as plt
import pandas as pd
from math import pi
# Create data
df = pd.DataFrame({
'group': ['A','B','C','D'], 'A1': [40, 1.5, 30, 4],'A2': [30, 20, 9, 34],'A3': [25, 39, 23, 24],
'A4': [20, 31, 33, 14],'A5': [30, 15, 32, 14],'A6': [35, 12, 26, 10]}) 
# finding the number of variables
c=list(df)[1:]
N = len(c)
# plot the first line of the data frame
values=df.loc[0].drop('group').values.flatten().tolist()
values += values[:1]
print("\n First Value of Each Variable : ", values)
# Finding angle of each axis in the plot - divide the plot / number of variable
angles = [n / float(N) * 2 * pi for n in range(N)]
angles += angles[:1]
print("\n Angles of each variable : ", angles) 
# Initialise the spider plot
ax = plt.subplot(111, polar=True)
# Draw one axe per variable and add labels 
plt.xticks(angles[:-1], c, color='blue', size=12)
# Draw ylabels
ax.set_rlabel_position(0)
plt.yticks([10,20,30], ["10","20","30"], color="red", size=8)
plt.ylim(0,40)
# Plot data
ax.plot(angles, values, linewidth=1, linestyle='dashed')
plt.title("A Radar Chart")
# Fill area
ax.fill(angles, values, 'r', alpha=0.1)
