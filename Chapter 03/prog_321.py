#Program 3.21: Designing a Treemap
# import libraries
import matplotlib.pyplot as plt
import squarify    
# Plotting a Treemap
squarify.plot(sizes=[5,15,30,20,40,20], label=["Group A", "Group B", "Group C", "Group D", "Group E", "Group F"], color=["red","blue","yellow", "green","pink","orange"], alpha=0.6 )
plt.axis('on')
plt.title('A Treemap')
# Show the graph
plt.show() 
