# Reference: https://github.com/rakshithardy/AI
import heapq
def neighbors(state):
    blank=state.index(0)
    row,col=divmod(blank,3)
    for dr,dc,move in [(-1,0,"Up"),(1,0,"Down"),(0,-1,"Left"),(0,1,"Right")]:
        r,c=row+dr,col+dc
        if 0<=r<3 and 0<=c<3:
            new=list(state)
            j=r*3+c
            new[blank],new[j]=new[j],new[blank]
            yield tuple(new),move
def heuristic(state):
    return sum(abs(i//3-goal.index(v)//3)+abs(i%3-goal.index(v)%3) for i,v in enumerate(state) if v)
def a_star(initial):
    pq=[(heuristic(initial),0,initial)]
    parent={initial:None}
    while pq:
        f,g,current=heapq.heappop(pq)
        if current==goal:
            path=[]
            while current is not None:
                path.append(current)
                current=parent[current]
            return path[::-1]
        for neighbor,_ in neighbors(current):
            if neighbor not in parent:
                parent[neighbor]=current
                heapq.heappush(pq,(g+1+heuristic(neighbor),g+1,neighbor))
    return None
print('Enter Initial State:')
initial=tuple(v for _ in range(3) for v in map(int,input().split()))
print('Enter Goal State:')
goal=tuple(v for _ in range(3) for v in map(int,input().split()))
solution=a_star(initial)
if solution is None: print('No solution exists.')
else:
    for i,state in enumerate(solution):
        print('Step',i)
        for j in range(0,9,3): print(*state[j:j+3])
    print('Total moves:',len(solution)-1)
