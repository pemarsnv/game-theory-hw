import sys
import random

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if (getDegree(graph, i) >= getDegree(graph,node) 
            and graph[node][i] == 1): 
            neighbours.append(i)
    return neighbours

def getNeighboursInSet(graph, iset, node):
    n_in_set = []
    for nb in getNeighbours(graph, node):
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
    
    print(f"Do we add node {node} to the set {iset} ?")
    if (isNodeAddable(graph, iset, node)):
        print(f"No neighbour of higher priority, adding {node} to independent set")
        iset.append(node)
        return True
    else:
        print(f"Neighbour of higher priority located, {node} ignored")
        return False
        
def checkRemoveNodeFromSet(graph, iset, node) : 
    
    print(f"Do we remove node {node} from the set {iset} ?")
    if (not isNodeRemovable(graph, iset, node)):
        print(f"No neighbour of higher priority, {node} ignored")
        return False
    print(f"Neighbour or higher priority located, {node} removed from independent set")
    iset.remove(node)
    return True
    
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

print("Graph successfully created, starting the asymmetric MDS-based IDS game")

independent_set = []

ne_found = False

move_count = 0

### If no node was able to improve its payoff within a loop,
### we have reached a Nash Equilibrum and can stop 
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

print(f"Independent set = {independent_set}")
print(f"Cardinality = {len(independent_set)}")   
print(f"Move count = {move_count}") 