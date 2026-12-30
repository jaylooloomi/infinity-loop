```python
"""R12 Compare removal cost against minimal conflict hitting sets."""
from itertools import combinations
from conflicts import feasible,solve

claims={'a':('A',0,0),'d':('D',1,1),'ab':('A','B',1),
        'bc':('B','C',1),'cd':('C','D',1),'b':('B',0,1),'ca':('C','A',0)}
conflicts=solve(claims)
choices=[]
for k in range(8):
    for omit in combinations(claims,k):
        ok=feasible([x for key,x in claims.items() if key not in omit])
        assert ok==all(set(omit).intersection(c) for c in conflicts)
        if ok:
            choices.append(omit)


def optimal(cost,must=()):
    scores={s:sum(cost[t] for t in s) for s in choices if set(must)<=set(s)}
    v=min(scores.values())
    return v,[s for s,c in scores.items() if c==v]


if __name__=='__main__':
    for w in [1,2,3]:
        print(w,optimal(dict(dict.fromkeys(claims,1),bc=w)))
    trap=dict(dict.fromkeys(claims,8),ca=1,bc=5)
    print('global',optimal(trap),'first ca',optimal(trap,['ca']))
    # Robust action across four choices of day semantics, weights fixed.
    for weight in (1,3):
        cost=dict(dict.fromkeys(claims,1),bc=weight)
        for x in (0,1):
            for y in (0,1):
                model=dict(claims,ab=('A','B',x),cd=('C','D',y))
                options=[sum(cost[t] for t in s) for k in range(8)
                         for s in combinations(model,k)
                         if feasible([v for a,v in model.items() if a not in s])]
                print(weight,x,y,min(options))
    relaxed={k:(a,b,0) if isinstance(b,str) else (a,b,c)
             for k,(a,b,c) in claims.items()}
    assert not feasible(relaxed.values())
```
