```python
"""R14. Coverage constraint and calendar density distortion."""
from abstain import *
data=[build(p) for p in models.values()]
target=F(119,1005)
cap=F(1,3)
feasible=[i for i in range(len(policies)) if all(F(cs[i][1],s)<=cap for s,cs,_ in data)]
print('admissible',len(feasible))
for oracle in ('unrestricted','same cap per model','uniform cap'):
    costs=[]
    for s,cs,_ in data:
        visible=cs if oracle=='unrestricted' else [q for q in cs if F(q[1],s)<=cap] if oracle=='same cap per model' else [cs[i] for i in feasible]
        frontier=[]
        for x,y in sorted(set(visible)):
            if not frontier or y<frontier[-1][1]: frontier.append((x,y))
        costs.append((s,cs,frontier))
    # Keep original table indices to avoid remapping oracle choices

    possible=[(l,h,q) for l,h,q in intervals(costs,target) if policies.index(q) in feasible]
    print(oracle,possible)
    for c in (F(0),F(1,3),F(1,2)):
        print(c,min((max((cs[i][0]+c*cs[i][1]-min(x+c*y for x,y in vis))/s for s,cs,vis in costs),policies[i]) for i in feasible))
p=models[(0,0,0),'*']
for d in range(4):
    group=[r for r in p if r[1]==d]
    yes=sum(r[1]<r[2] for r in group)
    print('day',d,'total',len(group),'true',yes,'announced',len(group) if d==0 else 0)
assert len(feasible)==128
assert max(sum(w for r,w in p.items() if r[1]==2) for p in models.values())==F(13,36)
assert sum(r[1] in (1,2) and r[1]<r[2] for r in p)==26
```
