# Reference: https://github.com/rakshithardy/AI
from itertools import combinations
def calculate_cost(state):
    return sum(state[i]==state[j] or abs(state[i]-state[j])==abs(i-j) for i in range(len(state)) for j in range(i+1,len(state)))
def generate_neighbours(state):
    for i,j in combinations(range(4),2):
        new=state.copy()
        new[i],new[j]=new[j],new[i]
        yield new

def hill_climbing():
    current=list(map(int,input('Enter initial state (4 numbers): ').split()))
    if sorted(current)!=[0,1,2,3]:
        print('Invalid input!'); return
    iteration=1
    while True:
        cost=calculate_cost(current)
        print('Iteration:',iteration,'Current State:',current,'Cost:',cost)
        if cost==0: print('Goal State Reached!'); break
        best=min(generate_neighbours(current),key=calculate_cost)
        if calculate_cost(best)>=cost: print('No better neighbour found!'); break
        current=best
        iteration+=1
    print('Final State:',current,'Final Cost:',calculate_cost(current))
hill_climbing()
