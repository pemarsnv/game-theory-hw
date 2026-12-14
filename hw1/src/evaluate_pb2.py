import random
import networkx as nx
import matplotlib.pyplot as plt

# Utilities

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if graph[node][i] == 1: neighbours.append(i)
    return neighbours

# Asymmetric MDS-based IDS Game functions

def getAssymetricNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if (getDegree(graph, i) >= getDegree(graph,node) 
            and graph[node][i] == 1): 
            neighbours.append(i)
    return neighbours

def getNeighboursInSet(graph, iset, node):
    n_in_set = []
    for nb in getAssymetricNeighbours(graph, node):
        if nb in iset : n_in_set.append(nb)
    return n_in_set

def isNodeRemovable(graph, iset, node):
    return (node in iset) and (len(getNeighboursInSet(graph, iset, node)) > 0)

def isNodeAddable(graph, iset, node):
    return (not node in iset) and (len(getNeighboursInSet(graph, iset, node)) == 0)

def getImprovableNodes(graph, iset):
    nodes = []
    for node in range(len(graph)): 
        if (isNodeAddable(graph, iset, node) or 
            isNodeRemovable(graph, iset, node)):
            nodes.append(node)
    return nodes

def checkAddNodeToSet(graph, iset, node) : 
    
    if (isNodeAddable(graph, iset, node)):
        iset.append(node)
        return True
    return False

def checkRemoveNodeFromSet(graph, iset, node) : 
    
    if (not isNodeRemovable(graph, iset, node)):
        return False
    iset.remove(node)
    return True

def execution(graph):
    
    independent_set = []
    move_count = 0

    ne_found = False

    while not ne_found:
        
        ne_found = True
        
        improvable_nodes = getImprovableNodes(graph, independent_set)
        random.shuffle(improvable_nodes)

        for node in improvable_nodes:
            
            move_count+=1
            
            if (node in independent_set) : 
                if checkRemoveNodeFromSet(graph, independent_set, node) :
                    ne_found = False
            else:
                if checkAddNodeToSet(graph, independent_set, node) :
                    ne_found = False
                    
    return len(independent_set), move_count

probabilities = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.999]

avg_cardinalities = []
avg_move_counts = []

n, k = 16, 4

for p in probabilities :
    
    cardinalities = []
    move_counts = []
    
    for i in range(500):
        
        graph = nx.watts_strogatz_graph(n, k, p)
        cardinality, move_count = execution(nx.to_numpy_array(graph))
        cardinalities.append(cardinality)
        move_counts.append(move_count)
        
    avg_cardinalities.append(sum(cardinalities)/500)
    avg_move_counts.append(sum(move_counts)/500)

plt.figure(figsize=(14, 5))

plt.suptitle("Asymmetric MDS-based IDS Game Comparison", x=0.5, ha='center')

plt.subplot(1, 2, 1)
plt.plot(probabilities, avg_cardinalities)
plt.xlabel("WS Rewiring Probability")
plt.ylabel("Average cardinality")

plt.subplot(1, 2, 2)
plt.plot(probabilities, avg_move_counts)
plt.ylabel("Average move count")
plt.xlabel("WS Rewiring Probability")

plt.show()