# Reference: https://github.com/rakshithardy/AI
facts=set()
for _ in range(int(input('Enter number of facts: '))):
    facts.add(tuple(input('Enter predicate and value: ').split()))
rules=[]
for _ in range(int(input('Enter number of rules: '))):
    premises=[tuple(input('Enter premise: ').split()) for _ in range(int(input('Enter number of premises: ')))]
    rules.append((premises,tuple(input('Enter conclusion: ').split())))
def match(pattern,fact,sub):
    if pattern[0]!=fact[0]: return None
    sub=sub.copy()
    if pattern[1].startswith('?'):
        v=pattern[1]
        if v in sub and sub[v]!=fact[1]: return None
        sub[v]=fact[1]
    elif pattern[1]!=fact[1]: return None
    return sub
def forward_chaining():
    changed=True
    while changed:
        changed=False
        for premises,conclusion in rules:
            subs=[{}]
            for p in premises:
                new_subs=[]
                for sub in subs:
                    for fact in facts:
                        result=match(p,fact,sub)
                        if result is not None: new_subs.append(result)
                subs=new_subs
            for sub in subs:
                new_fact=(conclusion[0],sub.get(conclusion[1],conclusion[1]))
                if new_fact not in facts:
                    facts.add(new_fact)
                    print('Derived:',new_fact)
                    changed=True
    query=tuple(input('Enter query: ').split())
    print('Query Proved!' if query in facts else 'Query Not Proved!')
forward_chaining()
