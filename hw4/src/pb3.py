import csv
import numpy as np

mens = []
womens = []

file = open("HW4_data/HW3_m_prefs_12x12.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    mens.append(row)
    
for i in range(len(mens)):
    for j in range(len(mens[i])):
        mens[i][j] = int(mens[i][j])
    
file = open("HW4_data/HW3_w_prefs_12x12.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    womens.append(row)
    
for i in range(len(womens)): 
    for j in range(len(womens[i])):
        womens[i][j] = int(womens[i][j])

def getTotalRankSum(matching):
    
    total_sum = 0
    
    for man, woman in matching.items():
                
        total_sum += getRankMan(matching, man, woman) + getRankWoman(matching, woman, man)
    
    return total_sum

def getRankMan(matching, man, woman):
    return mens[man].index(woman)
    
def getRankWoman(matching, woman, man):
    return womens[woman].index(man)
 
# Functions and variables to retrieve the man optimal matching 

mens_compromise = []
current_proposals = []

for w in womens: current_proposals.append('X')

# Simulates a woman's choice in the DA algorithm 
#   woman : index of the woman in the CSV
#   proposal : index of the proposing man in the CSV 
#   returns if the woman changed her mind
def chooseProposer(woman, proposal):
    
    # Retrieve the woman's preference 
    
    preference = womens[woman]
    
    # Check if the woman prefers the new proposal over her current option
    
    found = False 
    i = 0
    
    ## If she accepted no past proposal, the woman automatically accepts
    if current_proposals[woman] == 'X':
        current_proposals[woman] = proposal
        return True
    
    while (i < len(preference) and not found) : 
        
        # If we find the current proposer before the new proposer 
        # in the order of preferences of the woman, we keep the current
        if current_proposals[woman] == preference[i]:
            # The woman rejected the new proposer, so hes more
            # willing to compromise
            mens_compromise[int(proposal)]+= 1 
            found = True
            return False
           
        # If we find the new proposer before the current proposer 
        # in the order of preferences of the woman, we change
        if proposal == preference[i]:
            # The woman rejected the old proposer, so hes more
            # willing to compromise
            mens_compromise[int(current_proposals[woman])]+= 1 
            current_proposals[woman] = proposal
            found = True
            
            return True
            
        i+=1
        
    return False

# Returns the array of the id of all the men currently not matched 
def getFreeMen():
    
    taken_men = []
    men = []
    
    for man in current_proposals :
        if man != 'X':
            taken_men.append(man)
            
    for i in range (len(mens)):
        men.append(i)
    
    return np.setdiff1d(men, taken_men).tolist()

def getManOptimalMatching():
    
    for man in mens: mens_compromise.append(0)

    while len(getFreeMen()) > 0:
        
        for man in getFreeMen():
            
            mans_preference = mens[man][mens_compromise[man]]
            chooseProposer(mans_preference, man)     

    matching = {}

    max_c = max(current_proposals) + 1

    while len(matching) < len(mens):
        
        woman = current_proposals.index(min(current_proposals))
        man = min(current_proposals)
        matching[int(man)] = woman
        current_proposals[woman] = max_c
        
    return matching

# Function to compute the possible rotations in a matching 

def getRotations(matching):
    
    n = len(mens)
    rotations = []
    men_in_rotations = []
    
    for first_man in range(n):
        
        if first_man in men_in_rotations:
            continue
        
        cycle = []
        visited = []
        man = first_man
        
        while man not in visited:
            
            visited.append(man)
            woman = matching[man]
            cycle.append([man, woman])
            
            next_woman = getNextWoman(matching, man)
                
            if next_woman is None: break
        
            next_man = getFiance(matching, next_woman)
            
            if (next_man == first_man):
                
                ## Cycle completed!
                
                rotations.append(cycle)
                
                for m, _ in cycle:
                    men_in_rotations.append(m)
                    
                break
                
            man = next_man
    
    return rotations

def getNextWoman(matching, man):
    
    current_woman = matching[man]
    index = mens[man].index(current_woman) 
    
    for i in range(index+1, len(mens[man])):
        
        if doesWomanPreferMan(matching, mens[man][i], man):
            return mens[man][i]
    
    return None

def getFiance(matching, woman):
    
    for man in matching.keys():
        if matching[man] == woman: return man
        
    return None

def doesWomanPreferMan(matching, woman, man):
    
    for m in womens[woman]:
        
        if m == getFiance(matching, woman):
            return False
        if m == man:
            return True
    
    return False

def applyRotation(matching, rotation):
    
    new_matching = matching.copy()
    
    men = [pair[0] for pair in rotation]
    women = [pair[1] for pair in rotation]
    
    for i in range(len(rotation)-1):
        
        man = men[i]
        next_woman = women[i + 1]
        new_matching[man] = next_woman
            
    last_man = rotation[len(rotation)-1][0]
    first_woman = rotation[0][1]
    new_matching[last_man] = first_woman
    
    return new_matching

# Class and functions to use the tree 

class TreeNode:
    
    def __init__(self, matching):
        
        self.matching = matching
        self.rotations = getRotations(self.matching)
        self.children = []
        self.fairness = getTotalRankSum(self.matching)
        
        for rotation in self.rotations:
            children_matching = applyRotation(self.matching, rotation)
            self.children.append([rotation, TreeNode(children_matching)])
            
    def print(self):
        print("Matching:")
        print(self.matching)
        print("Available rotations:")
        print(self.rotations)
        print(f"Fairness: {self.fairness}")
        print("Children:")
        for rotation, child in self.children:
            print(f"- {rotation}")
            print(f"- {child.matching}")
            print(f"- Fairness: {child.fairness}")
    
    def exploreNode(self, visited=None):

        if visited is None:
            visited = set()
    
        state = tuple(sorted(self.matching.items()))
    
        if state in visited:
            return self
    
        visited.add(state)
        
        print("====== CANDIDATE =======")
        self.print()
    
        best_node = self
    
        for rotation, child in self.children:
    
            candidate = child.exploreNode(visited)
        
            if candidate.fairness < best_node.fairness:
    
                best_node = candidate
        
        return best_node
        
# Main loop 

first_node = TreeNode(getManOptimalMatching())

node = first_node

last_node = node.exploreNode()

print("======== RESULT ========")
last_node.print()