#Program 3.14: Designing a Violin Plot for three Different Species
import pandas as pd 
import seaborn as sns 
from matplotlib import pyplot as plt
#Loading the iris dataset
data = pd.read_csv("Iris.csv") 
fig, ax = plt.subplots(figsize =(9, 7)) 
#creating a violin plot
sns.violinplot(ax = ax, x = data["species"], y = data["sepal_length"] ) 
plt.title("Sepal Length of Different Species")
