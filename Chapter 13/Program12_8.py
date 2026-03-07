# Program 12.8: Employee Turnover Analytics
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read Dataset File
hr = pd.read_csv('HR_comma_sep.csv')
col_names = hr.columns.tolist()
# Display all columns
print("Column names:")
print(col_names)

# Display first five records
print("\n Sample data:")
print(hr.head())

# combine values "technical", "support" and "IT" and call "technical"
hr['Departments']=np.where(hr['Departments'] =='support', 'technical', hr['Departments'])
hr['Departments']=np.where(hr['Departments'] =='IT', 'technical', hr['Departments'])
hr.groupby('left').mean()
hr.groupby('Departments').mean()

# Plotting Turnover Frequency Graph
pd.crosstab(hr.Departments,hr.left).plot(kind='bar')
plt.title('Turnover Frequency for Department')
plt.xlabel('Department')
plt.ylabel('Frequency of Turnover')
plt.savefig('department_bar_chart')

# Plotting Stacked Bar Chart of Salary Level vs Turnover
table=pd.crosstab(hr.salary, hr.left)
table.div(table.sum(1).astype(float), axis=0).plot(kind='bar', stacked=True)
plt.title('Stacked Bar Chart of Salary Level vs Turnover')
plt.xlabel('Salary Level')
plt.ylabel('Proportion of Employees')
plt.savefig('salary_bar_chart')
