# Reference: https://github.com/rakshithardy/AI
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
def dfs(start,goal):
    stack=[(start,[])]
    visited=set()
    while stack:
        state,path=stack.pop()
        if state==goal: return path,state
        if state in visited: continue
        visited.add(state)
        for new,move in neighbors(state):
            if new not in visited: stack.append((new,path+[move]))
    return None,None
start=tuple(map(int,input("Enter initial state (use 0 for blank): ").split()))
goal=tuple(map(int,input("Enter goal state: ").split()))
path,solution=dfs(start,goal)
if solution:
    print('Path:', ' -> '.join(path))
    print('Solution:',solution)
else: print('No solution found.')
