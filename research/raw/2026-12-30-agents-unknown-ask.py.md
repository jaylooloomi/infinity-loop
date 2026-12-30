```python
"""Select one truthful Boolean query before a robust calendar repair."""
from itertools import product,combinations
from repair import claims,feasible

models=list(product((0,1),repeat=2))
costs=[]
for x,y in models:
    model=dict(claims,ab=('A','B',x),cd=('C','D',y))
    cost={}
    for k in range(8):
        for s in combinations(model,k):
            if feasible([v for a,v in model.items() if a not in s]):
                cost[s]=k+2*('bc' in s)
    costs.append(cost)
optimal=[min(c.values()) for c in costs]


def strategy(q):
    result={}
    for a in set(q):
        group=[i for i in range(4) if q[i]==a]
        common=set.intersection(*(set(costs[i]) for i in group))
        best=min(common,key=lambda s:(costs[group[0]][s],s))
        for i in group:
            result[i]=(costs[i][best]-optimal[i],best)
    return [result[i] for i in range(4)]


if __name__=='__main__':
    for q in ('0'+''.join(tail) for tail in product('01',repeat=3)):
        decisions=strategy(q)
        print(q,[v for v,_ in decisions],decisions[0][1],decisions[-1][1])
        assert (max(v for v,_ in decisions)==0)==(q=='0111')
```
