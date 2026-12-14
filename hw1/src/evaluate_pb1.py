import math
import networkx as nx
import matplotlib.pyplot as plt

# Utilities

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if graph[node][i] == 1: neighbours.append(i)
    return neighbours
 
# Weighted MIS game

def getPayoff(graph, iset, weights, node) : 
    neighbours = getNeighbours(graph, node)
    payoff = weights[node]
    for n in neighbours:
        if n in iset: payoff -= weights[n]
    return payoff

def addToIndependentSet(graph, iset, payoffs, node) :
    neighbours = getNeighbours(graph, node)
    for n in neighbours: 
        if (n in iset): 
            iset.remove(n)
            payoffs[n] = 0
    iset.append(node)
    
def getPriorities(graph, node_weights):
    
    priorities = []
    for node in range(len(graph)) : 
        priorities.append(node_weights[node]/(getDegree(graph, node)+1))
    return priorities

def getPriorityRanking(priorities):

    prio_ranking = []
    
    for n in range(len(priorities)):
        min_ind = priorities.index(min(priorities))
        prio_ranking.append(min_ind)
        priorities[min_ind] = math.inf 
        
    return prio_ranking

def getWeights(graph):
    
    weight = 0
    node_weights = []
    
    for n in range(len(graph)):
        weight+=1
        node_weights.append(weight)
        
    return node_weights

def execution(graph):
    
    independent_set = []
    payoffs = [0] * len(graph)
    move_count = 0

    ne_found = False

    while not ne_found:
        
        ne_found = True

        nodes = getPriorityRanking(getPriorities(graph, getWeights(graph)))

        for n in nodes:
            
            payoff = getPayoff(graph, independent_set, getWeights(graph), n)
            
            if payoff > payoffs[n]:
                move_count += 1
                ne_found = False
                addToIndependentSet(graph, independent_set, payoffs, n)
                payoffs[n] = getPayoff(graph, independent_set, getWeights(graph), n)

    return sum(payoffs), move_count

probabilities = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.999]

avg_cardinalities = []

avg_move_counts = []

n, k = 16, 4

for p in probabilities :
    
    cardinalities = []
    move_counts = []
    
    for i in range(500):
        
        graph = nx.watts_strogatz_graph(n, k, p)
        c, m = execution(nx.to_numpy_array(graph))
        cardinalities.append(c)
        move_counts.append(m)
        
    avg_cardinalities.append(sum(cardinalities)/500)
    avg_move_counts.append(sum(move_counts)/500)
    
plt.figure(figsize=(14, 5))

plt.suptitle("Weighted MIS Game Comparison", x=0.5, ha='center')

plt.subplot(1, 2, 1)
plt.plot(probabilities, avg_cardinalities)
plt.xlabel("WS Rewiring Probability")
plt.ylabel("Average cardinality")

plt.subplot(1, 2, 2)
plt.plot(probabilities, avg_move_counts)
plt.ylabel("Average move count")
plt.xlabel("WS Rewiring Probability")

plt.show()
        