import sys
import random

def getDegree(graph, node) : return sum(graph[node])

def getNeighbours(graph, node) : 
    neighbours = []
    for i in range(len(graph[node])):
        if (graph[node][i] == 1) :
            neighbours.append(i)
    return neighbours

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

print("Graph successfully created, starting the matching game")

matches = []
move_count = 0

### If no node was able to improve its payoff within a loop,
### we have reached a Nash Equilibrum and can stop 

while not len(getMatchableNodes(graph, matches)) == 0:
    
    matchable_nodes = getMatchableNodes(graph, matches)
    random.shuffle(matchable_nodes)

    for node in matchable_nodes:
        
        if isNodeMatchable(graph, matches, node):  # state might i have changed
            move_count += 1
            matchNode(graph, matches, node)

print(f"Matches = {matches}")
print(f"Cardinality = {len(matches)}")   
print(f"Move count = {move_count}") 