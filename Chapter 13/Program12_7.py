# Program 12.7: Employee Churn Analytics

# Import modules
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

sns.set_style('whitegrid')

# Read HR dataset
data = pd.read_csv('HR_comma_sep.csv')
print("\nFIRST FIVE RECORDS:\n")
display(data.head())
print("\nDATASET INFO:\n")
print(data.info())

# Employees who left the company
left_group = data.groupby('left')
print("\nAVERAGE FEATURES BASED ON EMPLOYEE STATUS (LEFT OR NOT):\n")
display(left_group.mean())

# Number of employees who left the company
left_count = data['left'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(left_count.index, left_count.values, color=['green','red'])
plt.title('Number of Employees Who Left the Company')
plt.xlabel('Employees Left Company (0=No, 1=Yes)')
plt.ylabel('Number of Employees')
plt.show()

print("\nNumber of employees who left and who are still remaining:\n", left_count)

# Number of employees involved in projects
project_count = data['number_project'].value_counts().sort_index()
plt.figure(figsize=(6,4))
plt.bar(project_count.index, project_count.values, color='skyblue')
plt.title('Number of Employees Involved in Projects')
plt.xlabel('Number of Projects')
plt.ylabel('Number of Employees')
plt.show()

# Number of years spent by employees in the company
time_spent_count = data['time_spend_company'].value_counts().sort_index()
plt.figure(figsize=(6,4))
plt.bar(time_spent_count.index, time_spent_count.values, color='orange')
plt.title('Years Spent by Employees in the Company')
plt.xlabel('Years in Company')
plt.ylabel('Number of Employees')
plt.show()

# Compiled bar plots for selected features
features = ['number_project', 'time_spend_company', 'Work_accident', 
            'left', 'promotion_last_5years', 'Departments ', 'salary']
plt.figure(figsize=(12,18))
for i, feature in enumerate(features):
    plt.subplot(4, 2, i+1)
    sns.countplot(x=feature, data=data, palette='Set2')
    plt.xticks(rotation=45)
    plt.title(f'Count of Employees by {feature}')
plt.tight_layout()
plt.show()

# K-Means Clustering for employees who left
left_emp = data[data.left == 1][['satisfaction_level', 'last_evaluation']]

# Create clusters
kmeans = KMeans(n_clusters=3, random_state=0).fit(left_emp)
left_emp['cluster_label'] = kmeans.labels_

# Scatter plot of clusters
plt.figure(figsize=(8,6))
plt.scatter(left_emp['satisfaction_level'], left_emp['last_evaluation'], 
            c=left_emp['cluster_label'], cmap='Accent', s=50)
plt.xlabel('Satisfaction Level')
plt.ylabel('Last Evaluation')
plt.title('3 Clusters of Employees Who Left')
plt.colorbar(label='Cluster Label')
plt.show()
