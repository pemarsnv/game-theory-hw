# game-theory-hw

This repository compiles the four Python assignments I completed for the [Game theory and its Applications](https://timetable.nycu.edu.tw/?r=main/crsoutline&Acy=114&Sem=2&CrsNo=535605&lang=en-us) course I followed at NYCU, taught by Professor [Li-Hsing Yen](https://people.cs.nycu.edu.tw/~lhyen/).\
Each assignment includes a **source code** folder and a **PDF report**. They explore what happens when players choose strategies based on what others do, and cover graph-based games, Nash Equilibria, agents that learn to cooperate and defect, and matching problems.

## homework content 📚

### [hw1](hw1) — graph-based games 🌐

Three graph-based games were implemented:
- a **Weighted independent-set game** (find a maximal independent set of the best weight possible),
- an **Asymmetric independent dominating-set game** (find a minimal dominating set),
- a **Matching game**.

My solving algorithms were then evaluated using graphs with an **increasing rewiring probability**, to compare how the **size of the resulting sets/matchings** and the **number of moves** evolved accordingly.

#### ▶️ how to run?

```sh
python hw1/src/114550829_HW1_main.py 3 010 101 010
```

The first argument is the number of nodes, and the remaining arguments are the rows of the graph's binary adjacency matrix.\
The program then runs the three games on the given graph, and returns six graphs representing the average cardinality and average move count as rewiring probability increases, for each game. 

### [hw2](hw2) — nash equilibria and best replies ⚖️

Two-player simulations of different games were implemented :
- **Pure-strategy Nash equilibrium**,
- **Mixed-strategy Nash equilibrium**,
- **Coordination** game,
- **Anti-coordination** game,
- **Battle of the Sexes**, 
- **Stag Hunt**.

They were then ran repeatedly to show how **beliefs**, **best replies**, and expected **payoffs** change over repeated rounds. 

#### ▶️ how to run?

```sh
cd hw2/src
python main.py
```

Then, answer the input with a number from 1 to 9 to run a simulation.
Each number represents one of the games, you may check the PDF report for more details on which game each number represents. 

### [hw3](hw3) — prisoner's dilemma 👮

I compared three agents : a **random baseline**, a **learning automaton**, and a **Deep-Q-Network**. 
Each agent faces four opponent strategies to the Prisoner's Dilemma: 
- **Tit-for-tat**,
- **Random play**,
- **Always cooperate**,
- **Always defect**.
The repository includes the saved models, their training, and their evaluation plots.

### [hw4](hw4) — stable matching 💕

I implemented four algorithms for matching people or assigning students to schools based on ranked preferences, and then tested them on datasets. 
- **Deferred acceptance** (find a stable matching by letting one side propose and the other side hold onto its preferred proposals),
- **Blocking pairs** (check whether two people in a given matching would both prefer each other over their assigned partners),
- **Matching rotations** (start from the proposer-optimal stable matching and explore alternative stable matchings to find one with a lower total preference rank),
- **School admissions** (assign students to schools using their ranked preferences, each school’s ranking of applicants, and its available seats).

#### ▶️ how to run?

```sh
python -m pip install numpy
cd hw4/src
python pb1.py
python pb2.py
python pb3.py
python pb4.py
```

Problems 1, 2, and 4 write solution CSVs, replacing files with the same names, while problem 3 prints its result to the terminal.

## technologies used ⚙️

| Assignment | Additional libraries |
| --- | --- |
| HW1 | NetworkX and Matplotlib for the evaluation scripts |
| HW2 | Python standard library |
| HW3 | NumPy, Matplotlib, Gymnasium, PyTorch, and Stable-Baselines3 |
| HW4 | NumPy for Problems 1 and 3 |
