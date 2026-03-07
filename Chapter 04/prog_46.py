#Program 4.6: Chi-square test Hypothesis Testing
#import python libraries
import statistics
import math

#Creating an array of numerical data
data = [38,40,45,53,47,43,55,48,	52, 49]
s = statistics.mean(data)
pop_var = 20
chi_crit = 16.919 # alpha level is 0.05 
N = 10
# Calculate standard deviation
sd=0
for e in data:
    sd += (float(e) - s)**2
sigma = math.sqrt(sd / (N-1))
s_var = sigma * sigma
chi_stat = (s_var / pop_var) * (N-1)

print("ONE SAMPLE CHI-SQUARE TEST RESULTS")
print("----------------------------------------\n")
print("Sample Mean                     : ",s)
print("Sample Size                     : ",N)
print("Sample Variance                 : ", round(s_var,2))
print("Population Variance             : ", round(pop_var,2))
print("chi-square Test Result          : ", round(chi_stat,3))
print("chi-square Critical             : ",round(chi_crit,3))

if (chi_stat < chi_crit):
    print("\n Null hypothesis is accepted. ")
else:
    print("\n Null hypothesis is rejected. ")
