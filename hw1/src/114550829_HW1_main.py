import sys
import math
import random

# Utilities

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if graph[node][i] == 1: neighbours.append(i)
    return neighbours

def getRelationshipsAndNodes() : 
    
    args = sys.argv
    args.pop(0)

    ### Check if there is any arguments 
    if len(args) <= 0:
        print("INPUT ERROR: Missing arguments")
        print("Example : 3 010 101 010")
        sys.exit(0)

    ### Check if the first argument is indeed a number
    if not args[0].isdigit():
        print("INPUT ERROR: The first argument should be the # of nodes")
        print("Example : 3 010 101 010")
        sys.exit(0)
        
    nb_nodes = int(args[0])
    args.pop(0)
    relationships = args
    
    if len(relationships) < (nb_nodes):
        print("INPUT ERROR: Relationship list not specified for all nodes")
        print("Example : 3 010 101 010")
        sys.exit(0) 
        
    if len(relationships) > (nb_nodes):
        print("INPUT ERROR: Too many arguments")
        print("Example : 3 010 101 010")
        sys.exit(0) 
        
    return (relationships, nb_nodes)

def getGraph(relationships, nb_nodes) :
    
    graph = []
    
    for r in relationships :
        
        ### Check if the right amount of relationships was specified
        ### in the computed relationship list 
        
        if len(r) < (nb_nodes):
            print("INPUT ERROR: Relationships not specified for all nodes")
            print("Example : 3 010 101 010")
            sys.exit(0) 
            
        if len(r) > (nb_nodes):
            print("INPUT ERROR: Too many relationships ")
            print("Example : 3 010 101 010")
            sys.exit(0) 
        
        node_row = []
            
        for n in r:
            
            ### Check if relationships are specified using 0 and 1
            if (not (n.isdigit() and (n=="0" or n=="1"))):
                print("INPUT ERROR")
                print("Please only specify 0 or 1 for relationships")
                sys.exit(0)
                
            node_row.append(int(n))
            
        graph.append(node_row)
        
    ### Check if the graph matrix is valid 
    for row in range(0, len(graph)):
        for col in range(0, len(graph)):
            if graph[row][col] != graph[col][row]:
                print("INPUT ERROR: Node relationships incorrect")
                sys.exit(0)
        if graph[row][row] != 0:
            print("INPUT ERROR: Node cannot be its own neighbour")
            sys.exit(0)
        
    return graph
 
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

# Matching Game function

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

relationships, nb_nodes = getRelationshipsAndNodes()
graph = getGraph(relationships, nb_nodes)

print("Graph:")
print(graph)

# Weighted MIS game execution

independent_set = []
payoffs = [0] * len(graph)

ne_found = False

while not ne_found:
    
    ne_found = True

    nodes = getPriorityRanking(getPriorities(graph, getWeights(graph)))

    for n in nodes:
        
        payoff = getPayoff(graph, independent_set, getWeights(graph), n)
        
        if payoff > payoffs[n]:
            ne_found = False
            addToIndependentSet(graph, independent_set, payoffs, n)
            payoffs[n] = getPayoff(graph, independent_set, getWeights(graph), n)

print("Requirement 1-1")
print(f"The cardinality of Weighted MIS Game is {len(independent_set)}")

# Asymmetric MDS-based IDS Game execution 

independent_set = []

ne_found = False

while not ne_found:
    
    ne_found = True
    
    improvable_nodes = getImprovableNodes(graph, independent_set)
    random.shuffle(improvable_nodes)

    for node in improvable_nodes:
                
        if (node in independent_set) : 
            if checkRemoveNodeFromSet(graph, independent_set, node) :
                ne_found = False
        else:
            if checkAddNodeToSet(graph, independent_set, node) :
                ne_found = False

print("Requirement 1-2")
print(f"The cardinality of Asymmetric MDS-based IDS Game is {len(independent_set)}")
    
# Matching Game execution

matches = []

while not len(getMatchableNodes(graph, matches)) == 0:
    
    matchable_nodes = getMatchableNodes(graph, matches)
    random.shuffle(matchable_nodes)

    for node in matchable_nodes:
        
        if isNodeMatchable(graph, matches, node):  # state might i have changed
            matchNode(graph, matches, node)
            
print("Requirement 2")
print(f"The cardinality of Matching Game is {len(matches)}")
    