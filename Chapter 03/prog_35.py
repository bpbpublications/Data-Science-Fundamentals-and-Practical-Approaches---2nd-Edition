#Program 3.5: Designing an Area Chart
import matplotlib.pyplot as plt
import seaborn as sns
# create data
x=range(1, 21)
y=[1,3,8,6,2,5,3,1,2,4,6,8,7,10,8,6,7,4,2,1]
#for applying grids in the chart
sns.set_style("whitegrid") 
# Change the color and its transparency
plt.fill_between( x, y, color="red", alpha=0.5)
#for adding a line to the area
plt.plot(x, y, color="black", alpha=0.8)
plt.title("Area Chart")
plt.xlabel('Values of X')
plt.ylabel('Values of Y')
plt.show()
