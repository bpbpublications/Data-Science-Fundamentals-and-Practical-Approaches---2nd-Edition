#Program 3.24: Demonstrating Interactive Data Visualization
# Importing required libraries
import plotly.express as px
import pandas as pd
# Creating a sample dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [23, 35, 45, 28, 40],
    'Salary': [50000, 70000, 80000, 60000, 75000]
}
# Convert data into a pandas DataFrame
df = pd.DataFrame(data)
# Create an interactive scatter plot using Plotly
fig = px.scatter(df, x='Age', y='Salary', text='Name', title='Age vs Salary')
# Add interactive hover and display the plot
fig.update_traces(textposition='top center', marker=dict(size=12, color='blue'))
fig.show()