#Program 4.4: z-test Hypothesis Testing
#import python libraries
import numpy as np
import pandas as pd

#using the winemag dataset
wine_data = pd.read_csv("winemag-data-130k-v2.csv")
points = wine_data['points']
mu = points.mean()
z_crit = 1.96 # alpha level is 0.05 
N = 10
x_bar = 90.2
sigma = points.std(ddof=0)
den = sigma/np.sqrt(N)
z_stat = (x_bar - mu)/den

print("ONE SAMPLE TWO TAILED z-TEST RESULTS")
print("----------------------------------------\n")
print("Hypothesized Population Mean    : ", round(mu,2))
print("Standard Deviation              : ", round(sigma,2))
print("Sample Size                     : ", N)
print("Sample Mean                     : ", x_bar)
print("z-test Result                   : ", round(z_stat,2))
print("z-critical                      : ", round(z_crit,2))

if (z_stat<z_crit):
    print("\n Null hypothesis is accepted. ")
else:
    print("\n Null hypothesis is rejected. ")
