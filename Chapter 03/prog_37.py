#Program 3.7: Designing a Pie Chart
import matplotlib.pyplot as plt
# Labeled Data to plot
labels = 'Fortran', 'C', 'C++', 'Java', 'R', 'Python'
sizes = [22, 64, 88, 123, 140, 215]
colors = ['silver', 'lightgreen', 'skyblue', 'lightpink', 'orange', 'gold']
explode = (0, 0, 0, 0, 0, 0.1)  # explode last slice
# Plot the pie chart
plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%', shadow=True)
plt.title("Percentage of Students Learning Different Programming Languages")
plt.axis('equal')
plt.show()
