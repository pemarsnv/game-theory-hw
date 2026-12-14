import sys
import math

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if graph[node][i] == 1: neighbours.append(i)
    return neighbours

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
    
# Arguments retrieval    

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

### Check if the right amount of relationship lists was specified

if len(relationships) < (nb_nodes):
    print("INPUT ERROR: Relationship list not specified for all nodes")
    print("Example : 3 010 101 010")
    sys.exit(0) 
    
if len(relationships) > (nb_nodes):
    print("INPUT ERROR: Too many arguments")
    print("Example : 3 010 101 010")
    sys.exit(0) 
    

graph = []
node_weights = []
weight = 0

### Build the graph based on the relationships between nodes
### (+ Compute weights of all nodes)

for r in relationships:
    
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
    
    weight+=1
    node_weights.append(weight)
        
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
   
print("Graph:")
print(graph)
print("Weights of all nodes:")
print(node_weights)

print("Graph successfully created, starting the weighted MIS game")


### Compute the priorities of each nodes and their ranking

priorities = []

for node in range(len(graph)) : 
    priorities.append(node_weights[node]/(getDegree(graph, node)+1))
    
prio_ranking = []

for n in range(len(priorities)):
    min_ind = priorities.index(min(priorities))
    prio_ranking.append(min_ind)
    priorities[min_ind] = math.inf
    
print(f"Priority ranking: {prio_ranking}")

independent_set = []
payoffs = [0] * len(graph)

ne_found = False

### If no node was able to improve its payoff within a loop,
### we have reached a Nash Equilibrum and can stop 
while not ne_found:
    
    ne_found = True

    for n in prio_ranking:
        
        payoff = getPayoff(graph, independent_set, node_weights, n)
        print(f"Payoff for adding {n} = {payoff}")
        
        if payoff > payoffs[n]:
            print(f"Adding {n}")
            print(f"Past payoff = {sum(payoffs)}")
            print(f"Past independent set = {independent_set}")
            ne_found = False
            addToIndependentSet(graph, independent_set, payoffs, n)
            payoffs[n] = getPayoff(graph, independent_set, node_weights, n)
            print(f"New payoff = {sum(payoffs)}")
            print(f"New independent set = {independent_set}")

        else:
            print(f"Not adding {n}")


print(f"Independent set = {independent_set}")
print(f"Payoff = {sum(payoffs)}")    