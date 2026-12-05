# Reference: https://github.com/rakshithardy/AI
import re
records={}
def max_value(node,alpha,beta,path):
    if isinstance(node,int):
        records[path]=('LEAF',node,alpha,beta)
        return node
    v=float('-inf')
    for i,child in enumerate(node):
        v=max(v,min_value(child,alpha,beta,path+(i,)))
        if v>=beta: break
        alpha=max(alpha,v)
    records[path]=('MAX',v,alpha,beta)
    return v
def min_value(node,alpha,beta,path):
    if isinstance(node,int):
        records[path]=('LEAF',node,alpha,beta)
        return node
    v=float('inf')
    for i,child in enumerate(node):
        v=min(v,max_value(child,alpha,beta,path+(i,)))
        if v<=alpha: break
        beta=min(beta,v)
    records[path]=('MIN',v,alpha,beta)
    return v
def display_tree(node,path=(),prefix='',is_last=True):
    if path not in records: return
    kind,value,alpha,beta=records[path]
    print(prefix+('└── ' if is_last else '├── ')+f'{kind} | Value: {value} | Alpha: {alpha} | Beta: {beta}')
    if isinstance(node,list):
        for i,child in enumerate(node):
            display_tree(child,path+(i,),prefix+('    ' if is_last else '│   '),i==len(node)-1)
s=input('Enter leaf groups: ')
groups=[list(map(int,g.split())) for g in re.findall(r'\(([^()]*)\)',s)]
if not groups or any(not g for g in groups): print('Invalid input')
else:
    tree=[groups[i:i+2] for i in range(0,len(groups),2)]
    result=max_value(tree,float('-inf'),float('inf'),())
    display_tree(tree)
    print('Final MAX value (Alpha):',result)
