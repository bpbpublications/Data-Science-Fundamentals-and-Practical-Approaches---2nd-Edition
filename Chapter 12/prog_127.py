# Program 12.7: Employee Churn Analytics
# import modules
import pandas  # for dataframes
import matplotlib.pyplot as plt # for plotting graphs
import seaborn as sns # for plotting graphs

# Reading HR Dataset File
data=pandas.read_csv('HR_comma_sep.csv')
print("\n DISPLAYING FIRST FIVE RECORDS \n ",data.head())
print("\n DISPLAYING DATASET STRUCTURE")
print(data.info())

# Employees who left the company
left = data.groupby('left')
print("\n DISPLAYING DETAIILS OF CUSTOMERS WHO LEFT AND WHO ARE STILL CONTINUING")
print(left.mean())

# Visualization Graph of the Number of employees who left the company
left_count=data.groupby('left').count()
plt.bar(left_count.index.values, left_count['satisfaction_level'])
plt.title('Number of Employees who Left the Company')
plt.xlabel('Employees Left Company')
plt.ylabel('Number of Employees')
plt.show()
print("\n Number of employees who left and who are still remaining \n",data.left.value_counts())

# Visualization Graph of the Number of employees involved in projects
num_projects=data.groupby('number_project').count()
plt.bar(num_projects.index.values, num_projects['satisfaction_level'])
plt.title('Number of Employees Involved in Projects')
plt.xlabel('Number of Projects')
plt.ylabel('Number of Employees')
plt.show()

# Visualization Graph of the Number of years spent by employees in the company 
time_spent=data.groupby('time_spend_company').count()
plt.bar(time_spent.index.values, time_spent['satisfaction_level'])
plt.title('Number of Years spent by Employees in the Company  ')
plt.xlabel('Number of Years Spend in Company')
plt.ylabel('Number of Employees')
plt.show()

# Compiled Results on Employees
features=['number_project','time_spend_company','Work_accident','left', 'promotion_last_5years','Departments ','salary']
fig=plt.subplots(figsize=(10,15))
for i, j in enumerate(features):
    plt.subplot(4, 2, i+1)
    plt.subplots_adjust(hspace = 1.0)
    sns.countplot(x=j,data = data)
    plt.xticks(rotation=90)
    plt.title("No. of employee")

from sklearn.cluster import KMeans
# Filter data
left_emp =  data[['satisfaction_level', 'last_evaluation']][data.left == 1]
# Create groups of employees using K-means clustering
kmeans = KMeans(n_clusters = 3, random_state = 0).fit(left_emp)

# Add new column "label" annd assign cluster labels.
left_emp['label'] = kmeans.labels_

# Draw scatter plot
plt.scatter(left_emp['satisfaction_level'], left_emp['last_evaluation'], c=left_emp['label'],cmap='Accent')
plt.xlabel('Satisfaction Level')
plt.ylabel('Last Evaluation')
plt.title('3 Clusters of employees who left')
plt.show()  
