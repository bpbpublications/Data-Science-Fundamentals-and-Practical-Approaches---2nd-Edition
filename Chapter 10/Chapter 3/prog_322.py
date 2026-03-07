#Program 3.22: Designing a Parallel Coordinates Pot
# import libraries
import seaborn as sns
import matplotlib.pyplot as plt
from pandas. plotting import parallel_coordinates
# Select the iris dataset
iris_data = sns.load_dataset('iris')
 # Make the plot
parallel_coordinates(iris_data, 'species', colormap=plt.get_cmap("Set1"))
plt.title('Parallel Coordinates Plot')
plt.show() 
