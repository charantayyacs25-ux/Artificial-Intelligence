# Reference: https://github.com/rakshithardy/AI
import random, math
def calculate_cost(state):
    return sum(state[i]==state[j] or abs(state[i]-state[j])==abs(i-j) for i in range(len(state)) for j in range(i+1,len(state)))
def generate_neighbour(state):
    new=state.copy()
    col=random.randint(0,7)
    row=random.randint(0,7)
    while row==new[col]: row=random.randint(0,7)
    new[col]=row
    return new

def simulated_annealing():
    current=[random.randint(0,7) for _ in range(8)]
    T=100
    cooling_rate=0.995
    print('Initial State:',current,'Initial Cost:',calculate_cost(current))
    for iteration in range(1,3):
        cost=calculate_cost(current)
        if cost==0 or T<=0.1: break
        new=generate_neighbour(current)
        next_cost=calculate_cost(new)
        delta=cost-next_cost
        probability=1 if delta>0 else math.exp(delta/T)
        accepted=delta>0 or random.random()<probability
        if accepted: current=new
        print('Iteration:',iteration,'Current Cost:',cost,'Neighbour State:',new,'Neighbour Cost:',next_cost,'Delta E:',delta,'Temperature:',T,'Acceptance Probability:',probability,'Accepted:',accepted,'New Current State:',current)
        T*=cooling_rate
    print('Final State:',current,'Final Cost:',calculate_cost(current))
    print('Goal State Reached!' if calculate_cost(current)==0 else 'Solution not found within the temperature limit.')
simulated_annealing()
