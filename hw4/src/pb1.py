import csv 
import numpy as np

mens = []
womens = []

mens_compromise = []
current_proposals = []

file = open("HW4_data/HW1_men_prefs.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    mens.append(row)
    
file = open("HW4_data/HW1_women_prefs.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    womens.append(row)
    current_proposals.append('X')
    
# Simulates a woman's choice in the DA algorithm 
#   woman : index of the woman in the CSV
#   proposal : index of the proposing man in the CSV 
#   returns a boolean indicating if the woman changed her mind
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
    
# Returns the list of the ids of all men available 
def getFreeMen():
    
    taken_men = []
    men = [str(i) for i in range (len(mens))]
    
    for man in current_proposals :
        if man != 'X':
            taken_men.append(man)
    
    return np.setdiff1d(men, taken_men).tolist()

# Main loop

mens_compromise = [0 for m in mens]

while len(getFreeMen()) > 0:
    
    print("Men available:")
    print(getFreeMen())
    print("Women's current choices:")
    print(current_proposals)
    
    for man in getFreeMen():
        
        index = int(man)
        mans_preference = mens[index][mens_compromise[index]]
        accept = chooseProposer(int(mans_preference), man)     
        
        if (accept):
            print(f"Men {man} proposed to woman {mans_preference}, who accepted")
        else:
            print(f"Men {man} proposed to woman {mans_preference}, who refused")
        
print("Men available:")
print(getFreeMen())
print("Women's current choices:")
print(current_proposals)
print("No man who wants to propose is left, the matching game is over.")

data = []

for i in range(len(current_proposals)): 
    current_proposals[i] = int(current_proposals[i])

max_c = max(current_proposals) + 1

while len(data) < len(mens):
    
    woman = current_proposals.index(min(current_proposals))
    man = min(current_proposals)
    data.append([int(man), woman])
    current_proposals[woman] = max_c

with open('HW1_solution.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["man_id", "woman_id"])
    writer.writerows(data)
