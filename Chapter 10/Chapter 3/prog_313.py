#Program 3.13: Designing a Bubble Plot of Varying Colors
import matplotlib.pyplot as plt
import numpy as np
# create data
x = np.random.rand(50)
y = np.random.rand(50)
z = np.random.rand(50)
colors = np.random.rand(50) 
# use the scatter function to create a bubble plot
plt.scatter(x, y, s=z*1500, c=colors, alpha=0.6)
plt.title("Bubble Plot")
plt.xlabel("Values of X")
plt.ylabel("Values of Y")
plt.show()
