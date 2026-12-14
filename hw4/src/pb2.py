import csv

mens = []
womens = []

file = open("HW4_data/HW2_m_prefs_10x10.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    mens.append(row)
    
for i in range(len(mens)):
    for j in range(len(mens[i])):
        mens[i][j] = int(mens[i][j])
    
file = open("HW4_data/HW2_w_prefs_10x10.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    womens.append(row)
    
for i in range(len(womens)): 
    for j in range(len(womens[i])):
        womens[i][j] = int(womens[i][j])
 
Matching_1, Matching_2, Matching_3 = None, None, None

with open("HW4_data/HW2_matching_cases.csv", 'r') as f:
    exec(f.read())

print(Matching_1)
print(Matching_2)
print(Matching_3)

# Returns the list of men a given woman prefers over the man who she
# was matched with in a given matching
def getPreferredOverWoman(matching, woman):
    
    man = None
    for m, w in matching.items():
        if w == woman: man = m
        
    found = False 
    i = 0
    preferred = []
    while not found and i<len(womens[woman]):
        
        if womens[woman][i] == man: 
            found = True
        else:
            preferred.append(womens[woman][i])
        
        i+=1
    
    return preferred

# Returns the list of men a given woman prefers over the man who she
# was matched with in a given matching
def getPreferredOverMan(matching, man):
    
    woman = matching[man]
        
    found = False 
    i = 0
    preferred = []
    
    while not found and i<len(mens[int(man)]):
        
        if mens[man][i] == woman: 
            found = True
        else:
            preferred.append(mens[man][i])
        
        i+=1
    
    return preferred

# Returns the list of the first blocking pairs
# for each couple (if there is blocking pairs) in a given matching  
def getBlockingPairs(matching):
    
    pairs = []
    
    for man in matching.keys():
        
        ## Retrieve all the women a man prefers over his wife 
        preferred_women = getPreferredOverMan(matching, man)
        
        for woman in preferred_women:
            
            preferred_men = getPreferredOverWoman(matching, woman)
            
            ## If the preferred woman also prefers the man over her husband,
            ## we have a blocking pair 
            if man in preferred_men: 
                pairs.append((man, woman))
                ## Once we found a pair that blocks that one couple
                ## of the current matching, we go on to the other couple
                break
            
    return pairs

# Main loop
print(getBlockingPairs(Matching_1))
print(getBlockingPairs(Matching_2))
print(getBlockingPairs(Matching_3))

with open('HW2_solution.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    
    pairs_1 = getBlockingPairs(Matching_1)
    pairs_2 = getBlockingPairs(Matching_2)
    pairs_3 = getBlockingPairs(Matching_3)
    
    pairs = [pairs_1, pairs_2, pairs_3]
    
    for i in range(len(pairs)):
        
        if (len(pairs[i]) == 0): 
            file.write("Matching_+"+str(i+1)+" : STABLE\n")
        else: 
            file.write("Matching_"+str(i+1)+" : UNSTABLE\n")
        file.write("Blocking pairs: "+str(pairs[i])+"\n")