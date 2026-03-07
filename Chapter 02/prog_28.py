#Program 2.8: Python Code for Outlier Detection and Removal
import numpy as np
from matplotlib import pyplot as plt 
 
data = [3, 386, 479, 627, 20, 523, 482, 483, 542, 699, 535, 617, 577, 471, 615, 583, 441, 562, 563, 527, 433,541, 585,704,443, 569, 430, 331, 511, 440,579, 341, 545, 615, 548, 439,556, 442, 624, 444]
data = sorted(data)
print("Original List \n", data) 

a = np.array(data) #For plotting a Histogram
plt.hist(a, bins = [0,100,200,300,400,500,600,700,800]) 
plt.title("histogram") 
plt.show()

#Creating a Dataset without Outliers
q1, q3 = np.percentile(data,[25,75])
iqr=q3-q1
LB = q1 - (1.5 * iqr) 
UB = q3 + (1.5 * iqr) 
final_list = [x for x in data if (x > LB)]
final_list = [x for x in final_list if (x < UB)]

plt.hist(final_list, bins = [0,100,200,300,400,500,600,700,800]) 
plt.title("histogram") 
plt.show()
