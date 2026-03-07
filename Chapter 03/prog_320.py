#Program 3.20: Designing a Venn Diagram
from matplotlib import pyplot as plt
from matplotlib_venn import venn3, venn3_circles
# Create the Venn Diagram
v = venn3(subsets=(1, 2, 5, 6, 7, 9, 1, 3, 4, 5, 6, 8,3, 5, 6, 7, 8, 10), set_labels = ('X', 'Y', 'Z'))
c = venn3_circles(subsets=(1, 2, 5, 6, 7, 9, 1, 3, 4, 5, 6, 8,3, 5, 6, 7, 8, 10), linestyle='dashed')
# Add the title and annotation
plt.title("A Venn diagram")
# Show it
plt.show() 
