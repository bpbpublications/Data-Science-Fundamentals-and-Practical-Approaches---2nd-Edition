#Program 3.4: Designing a Line Chart
# importing the required module 
import matplotlib.pyplot as plt 
#x axis values 
x = [2001, 2002, 2003, 2004, 2005, 2006, 2007]
#corresponding y1 and y2 axis values 
y1 = [1, 4, 6, 7, 3, 8, 9] 
y2 = [14, 16, 19, 13, 15, 11, 18] 
#multiple line plot
plt.plot(x, y1, marker='o', markerfacecolor='blue', markersize=10, color='skyblue', linewidth=4, label='Company A')
plt.plot(x, y2, marker='D', markersize=10, color='green', linewidth=2, label='Company B')
#naming the x axis 
plt.xlabel('Year') 
#naming the y axis 
plt.ylabel('Sales (in Lakhs) in Companies') 
#giving a title to graph 
plt.title('Sales Trend of Two Companies') 
#display legend
plt.legend(loc='lower right')
plt.show()
