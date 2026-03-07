#Program 3.8: Designing a Donut Chart
import matplotlib.pyplot as plt
# Labeled Data to plot
labels = 'Fortran', 'C', 'C++', 'Java', 'R', 'Python'
sizes = [22, 64, 88, 123, 140, 215]
colors = ['silver', 'lightgreen', 'skyblue', 'lightpink', 'orange', 'gold']
explode = (0, 0, 0, 0, 0, 0.1)  # explode a slice if required

#Create a donut chart
plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%', shadow=True)
#draw a circle at the center of pie to make it look like a donut
circle = plt.Circle((0,0),0.75,color='black', fc='white', linewidth=1.25)
Figure = plt.gcf()
fig.gca().add_artist(circle)
# Set aspect ratio to be equal so that pie is drawn as a circle.
plt.axis('equal')
plt.title("Percentage of Students Learning Different Programming Languages")
plt.show()  
