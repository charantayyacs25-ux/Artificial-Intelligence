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
def dls(state,goal,depth,path,visited):
    if state==goal: return path
    if depth==0: return None
    visited.add(state)
    for new,move in neighbors(state):
        if new not in visited:
            result=dls(new,goal,depth-1,path+[move],visited)
            if result is not None: return result
    visited.remove(state)
    return None

def ids(start,goal):
    depth=0
    while True:
        print('Searching at depth:',depth)
        result=dls(start,goal,depth,[],set())
        if result is not None: return result
        depth+=1
start=tuple(map(int,input("Enter initial state (use 0 for blank): ").split()))
goal=tuple(map(int,input("Enter goal state: ").split()))
path=ids(start,goal)
print('Path:', ' -> '.join(path))
print('Number of steps:',len(path))
