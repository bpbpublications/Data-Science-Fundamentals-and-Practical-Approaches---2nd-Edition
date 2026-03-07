#Program 3.6: Designing a Stacked Area Chart
import matplotlib.pyplot as plt
# Create data
x=range(1,8)
y=[ [1,3,5,7,9,9,10], [2,1,6,9,8,12,14], [2,6,7,10,14,15,14]]
# create your own color palette
palette = ["#FB9264", "#7457DF", "#29C20B"]
# Plot the graph
plt.stackplot(x,y, labels=['Area 1','Area 2','Area 3'], colors=palette)
plt.legend(loc='upper left')
plt.title("Stacked Area Chart")
plt.xlabel('Values of X')
plt.ylabel('Values of Y')
plt.show()
