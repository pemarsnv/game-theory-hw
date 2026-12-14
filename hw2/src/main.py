import subprocess
import sys

scripts = [
    "q1.py",
    "q2.py",
    "q3.py",
    "q4.py",
    "q5.py",
    "q6.py",
    "q7.py",
    "q8.py",
    "q9.py"
]

print("Q1 - One pure-strategy NE")
print("Q2 - Two or more pure-strategy NE")
print("Q3 - Two or more pure-strategy NE")
print("Q4 - Mixed-strategy NE")
print("Q5 - Best-reply path")
print("Q6 - Pure-coordination game")
print("Q7 - Anti-coordination game")
print("Q8 - Battle of the Sexes")
print("Q9 - Stag Hunt game")
game = input("Which game do you want to play ? (1,2,3...9)    ")

print(game)

match game:
    
    case "1":
        
        result = subprocess.run(
            [sys.executable, "q1.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "2": 
        
        result = subprocess.run(
            [sys.executable, "q2.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "3":
        
        result = subprocess.run(
            [sys.executable, "q3.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "4":
        
        result = subprocess.run(
            [sys.executable, "q4.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "5":
        
        result = subprocess.run(
            [sys.executable, "q5.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "6":
        
        result = subprocess.run(
            [sys.executable, "q6.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "7":
        
        result = subprocess.run(
            [sys.executable, "q7.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "8":
        
        result = subprocess.run(
            [sys.executable, "q8.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
    case "9":
        
        result = subprocess.run(
            [sys.executable, "q9.py"],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
            
            
    case _:
        
        print("No such game found.")