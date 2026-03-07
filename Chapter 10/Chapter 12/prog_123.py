# Program 12.3: Preprocessing of Data
# importing the necessary modules
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
%matplotlib inline
sns.set_style('ticks')
surveydata = pd.read_csv('record.csv')
surveydata.head()
If the problem requires filtering the age into different groups, then it can be accomplished by writing a plain Python function as follows:
def groupbyage(age):
    #age of each participant is mapped to a group
    #convert string age if any into numeric age value
    age= int(age)
    if age < 30:
        group = '<30'
    if age in range (30,50):
        group ='30-49'
    return group
