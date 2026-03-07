#Program 2.6: Python Code for Outlier Detection 
# identify outliers with a standard deviation
from numpy.random import seed, randn
from numpy import mean, std

# seed the random number generator
seed(1)
# generate dataset
data = 5 + randn(1000) + 50
print("\n OUTLIER DETECTION")
print("--------------------")
print("\n Total Number of Observations: %d" % len(data))

# calculate summary statistics
mean, std = mean(data), std(data)

# identify outliers
threshold = std * 3
lower, upper = mean - threshold, mean + threshold
outliers = [x for x in data if x < lower or x > upper]
non_outliers = [x for x in data if x >= lower and x <= upper]
print("\n Outlier Values : \n ", outliers)
print('\n\n Identified outliers: %d' % len(outliers))
print(' Non-outlier observations: %d' % len(non_outliers))
