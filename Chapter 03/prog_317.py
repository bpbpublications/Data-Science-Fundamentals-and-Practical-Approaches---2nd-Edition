#Program 3.17: Designing a Heat Map 
import seaborn as sns
import pandas as pd
#Load Dataset
d= pd.read_csv("Position_Salaries.csv")
# plot heat map
d = d.pivot("Position", "Level", "Salary")
sns.heatmap(d)
