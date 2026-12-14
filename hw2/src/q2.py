from random import randint

p1_payoff = [[2,1],
             [0,3]]
p2_payoff = [[2,0],
             [1,3]]

p1_prior = [randint(1,10), randint(1,10)]
p2_prior = [randint(1,10), randint(1,10)] 

p1_prior = [1,1]
p2_prior = [1,1] 

past_p1 = []
past_p2 = []

def getP1Payoffs():
    
    r1_payoff = ((p2_prior[0]/sum(p2_prior)) * p1_payoff[0][0] 
                 + (p2_prior[1]/sum(p2_prior)) * p1_payoff[0][1])
    
    r2_payoff = ((p2_prior[0]/sum(p2_prior)) * p1_payoff[1][0] 
                 + (p2_prior[1]/sum(p2_prior)) * p1_payoff[1][1])
    
    return r1_payoff, r2_payoff
    
def getP2Payoffs():
    
    c1_payoff = ((p1_prior[0]/sum(p1_prior)) * p2_payoff[0][0] 
                 + (p1_prior[1]/sum(p1_prior)) * p2_payoff[1][0])
    
    c2_payoff = ((p1_prior[0]/sum(p1_prior)) * p2_payoff[0][1] 
                 + (p1_prior[1]/sum(p1_prior)) * p2_payoff[1][1])
    
    return c1_payoff, c2_payoff
    
def makeChoices():
    
    r1, r2 = getP1Payoffs()
    c1, c2 = getP2Payoffs()
    
    r, c = "", ""
    
    if (r1 > r2) :
        p1_prior[0]+=1
        r = "r1"
    if (r1 < r2) :
        p1_prior[1]+=1
        r = "r2"
    if (r1 == r2) :
        choice = randint(1,2)
        if (choice == 1):
            p1_prior[0]+=1
            r = "r1"
        if (choice == 2):
            p1_prior[1]+=1
            r = "r2"
            
    if (c1 > c2) :
        p2_prior[0]+=1
        c = "c1"
    if (c1 < c2) :
        p2_prior[1]+=1
        c = "c2"
    if (c1 == c2) :
        choice = randint(1,2)
        if (choice == 1):
            p2_prior[0]+=1
            c = "c1"
        if (choice == 2):
            p2_prior[1]+=1
            c = "c2"
            
    return r, c

def checkConvergenceNE(r,c):
        
    past_p1.append(r)
    past_p2.append(c)
    
    if (len(past_p1) > 10):
        
        past_p1.pop(0)
        past_p2.pop(0)
        
    if (len(past_p1) == 10):
        
        return (len(set(past_p1)) == 1) and (len(set(past_p2)) == 1)
    
    return False
            
print("Q2: Two or more pure-strategy NE")

round_nb = 0

convergence = False
r,c = "NA",  "NA"

print("-----------------------------------------------------------------------------")
print("| Round | P1 act | P2 act | P1 prior | P2 prior |  P1 payoff  |  P2 payoff  |")

while (not convergence and not round_nb >= 50) :
    
    print("-----------------------------------------------------------------------------")
    p1_r1, p1_r2 = getP1Payoffs()
    p2_c1, p2_c2 = getP2Payoffs()
    print(f"|   {round_nb}   |   {r}   |   {c}   |  {p1_prior}  |  {p2_prior}  | {p1_r1:5.1f}, {p1_r2:4.1f} | {p2_c1:5.1f}, {p2_c2:4.1f} |")
    r,c = makeChoices()
    convergence = checkConvergenceNE(r,c)
    round_nb+=1
        
p1_r1, p1_r2 = getP1Payoffs()
p2_c1, p2_c2 = getP2Payoffs()
print("-----------------------------------------------------------------------------")
print(f"|   {round_nb}   |   {r}   |   {c}   |  {p1_prior}  |  {p2_prior}  | {p1_r1:5.1f}, {p1_r2:4.1f} | {p2_c1:5.1f}, {p2_c2:4.1f} |")
print("-----------------------------------------------------------------------------")
     
print(f"Observing convergence to pure-strategy NE ({r}, {c})")

