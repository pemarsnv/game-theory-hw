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

# Matching Game functions

def isNodeMatched(matches, node):
    for m in matches:
        if node in m : return True
    return False

def getSingleNodes(graph, matches):
    nodes = []
    for node in range(len(graph)): 
        if (not isNodeMatched(matches, node)): nodes.append(node)
    return nodes

def getCompatibleNodes(graph, matches, node):
    matchable = list(set(getNeighbours(graph, node)).intersection(getSingleNodes(graph, matches)))
    return matchable

def isNodeMatchable(graph, matches, node):
    return not isNodeMatched(matches, node) and len(getCompatibleNodes(graph, matches, node)) > 0
    
def getMatchableNodes(graph, matches):
    nodes = []
    for node in range(len(graph)): 
        if (isNodeMatchable(graph, matches, node)): nodes.append(node)
    return nodes
    
def matchNode(graph, matches, node):
    match = [node, getCompatibleNodes(graph, matches, node)[0]]
    matches.append(match)

def execution(graph):
    
    matches = []
    move_count = 0

    ### If no node was able to improve its payoff within a loop,
    ### we have reached a Nash Equilibrum and can stop 

    while not len(getMatchableNodes(graph, matches)) == 0:
        
        matchable_nodes = getMatchableNodes(graph, matches)
        random.shuffle(matchable_nodes)

        for node in matchable_nodes:
                        
            if isNodeMatchable(graph, matches, node):  
                matchNode(graph, matches, node)
                move_count += 1
                
    return len(matches), move_count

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

plt.suptitle("Matching Game Comparison", x=0.5, ha='center')

plt.subplot(1, 2, 1)
plt.plot(probabilities, avg_cardinalities)
plt.xlabel("WS Rewiring Probability")
plt.ylabel("Average cardinality")

plt.subplot(1, 2, 2)
plt.plot(probabilities, avg_move_counts)
plt.ylabel("Average move count")
plt.xlabel("WS Rewiring Probability")

plt.show()
        
        