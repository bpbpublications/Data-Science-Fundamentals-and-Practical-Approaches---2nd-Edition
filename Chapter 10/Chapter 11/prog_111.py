# Program 11.1: Python Code for Creating Social Network Graph 
# import the pandas library
import networkx as nx
from operator import itemgetter

graph1 = nx.Graph()
graph1.add_edge('Node1','Node2')
graph1.add_edge('Node1','Node3')
graph1.add_edge('Node1','Node4')
graph1.add_edge('Node1','Node5')
graph1.add_edge('Node2','Node3')
graph1.add_edge('Node2','Node4')
graph1.add_edge('Node2','Node5')
graph1.add_edge('Node6','Node5')
graph1.add_edge('Node6','Node4')
nx.draw_networkx(graph1)

# Displaying Graph Information
print(nx.info(graph1))
density = nx.density(graph1)
print("Network density:", density)
# Displaying Degree of each node
print("\n Nodes Degree : ",nx.degree(graph1))
# Displaying Top 3 Nodes Based on Highest Degree
degree_dict = dict(graph1.degree(graph1.nodes()))
nx.set_node_attributes(graph1, degree_dict, 'degree')
sorted_degree = sorted(degree_dict.items(), key=itemgetter(1), reverse=True)
print("\n Top 3 nodes by degree:")
for d in sorted_degree[:3]:
    print(d)

# Displaying Clustering Coefficients of each node
print("\n Clustering Coefficients : ", nx.clustering(graph1))
# Displaying eccentricity of each node
print("\n Eccentricity : ", nx.eccentricity(graph1))
