# Program 12.3: Preprocessing of Data

# Import necessary modules
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Enable inline plotting for Jupyter Notebook
%matplotlib inline

# Set seaborn style
sns.set_style('ticks')

# Load dataset
surveydata = pd.read_csv('record.csv')

# Display the first 5 records
print("First 5 records of the dataset:")
display(surveydata.head())

# Optional: Basic info and summary statistics
print("\nDataset Information:")
surveydata.info()

print("\nSummary Statistics:")
display(surveydata.describe())

# Optional: Check for missing values
print("\nMissing values per column:")
print(surveydata.isnull().sum())
