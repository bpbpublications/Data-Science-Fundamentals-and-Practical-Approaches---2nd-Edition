#Program 4.1: Measures of Frequency
import pandas as pd
t = pd.read_csv("freq.csv") 
print("\n DATASET VALUES")
print("---------------- ");
print(t)
#Displaying Frequency Distribution
df = pd.DataFrame(t)
print("\n FREQUENCY DISTRIBUTION")
print("------------------------ \n")
d = df.groupby(['Gender', 'Result']).size().unstack().reset_index()
d['Total'] = (d['P'] + d['F'])
d['Pass_Percentage'] = d['P'] / d['Total']
d['Fail_Percentage'] = d['F'] / d['Total']
print(d[:5])
#Displaying Visualization Graph
print("\n\n Bar Chart for Each Combination of Feature")
print("-----------------------------------------------")
df.apply(pd.value_counts).T.stack().plot(kind='bar')
