#Program 4.5: t-test Hypothesis Testing
#import python libraries
import numpy as np
import statistics
import math

#Creating an array of numerical data
data = [480, 520, 410, 556, 505, 610, 470, 464, 530, 485]
s = statistics.mean(data)
pm=450
t_crit = 1.83 # alpha level is 0.05 
N = 10
# Calculate standard deviation
sd=0
for e in data:
    sd += (float(e) - s)**2
sigma = math.sqrt(sd / (N-1))
den = sigma/np.sqrt(N)
t_stat = (s - pm)/den

print("ONE SAMPLE TWO TAILED t-TEST RESULTS")
print("----------------------------------------\n")
print("Hypothesized Population Mean    : ", round(pm,2))
print("Sample Mean                     : ",s)
print("Sample Size                     : ",N)
print("Standard Deviation              : ", round(sigma,2))
print("t-test Result                   : ",round(t_stat,2))
print("t-critical                      : ",round(t_crit,2))

if (t_stat<t_crit):
    print("\n Null hypothesis is accepted. ")
else:
    print("\n Null hypothesis is rejected. ")
