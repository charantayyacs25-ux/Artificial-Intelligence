# Reference: https://github.com/rakshithardy/AI
from itertools import product
def entails():
    n=int(input('Enter number of propositions: '))
    symbols=input('Enter propositions: ').lower().split()
    if len(symbols)!=n or len(set(symbols))!=n: print('Invalid propositions!'); return
    m=int(input('Enter number of KB statements: '))
    kb=[input(f'Enter KB {i+1}: ').lower() for i in range(m)]
    q=int(input('Enter number of queries: '))
    queries=[input(f'Enter Query {i+1}: ').lower() for i in range(q)]
    def evaluate(expr,model):
        return eval(expr,{'__builtins__':{}},model)
    results=[True]*q
    headers=[s.upper() for s in symbols]+[f'KB{i+1}' for i in range(m)]+['KB']+[f'Q{i+1}' for i in range(q)]
    print(' | '.join(headers))
    for values in product([True,False],repeat=n):
        model=dict(zip(symbols,values))
        kv=[evaluate(e,model) for e in kb]
        kt=all(kv)
        qv=[evaluate(e,model) for e in queries]
        print(' | '.join('T' if x else 'F' for x in list(values)+kv+[kt]+qv))
        for i in range(q):
            if kt and not qv[i]: results[i]=False
    for i,result in enumerate(results): print(f'Query {i+1}:', 'Entailed' if result else 'Not Entailed')
entails()
