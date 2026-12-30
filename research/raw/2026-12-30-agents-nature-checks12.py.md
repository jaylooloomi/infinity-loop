```python
from fractions import Fraction as F
from itertools import product
from collections import Counter

regret=Counter()
for gap in product((0,1),repeat=3):
    rows=[(a,b,c,d) for a in range(4) for b in range(a+gap[0],4)
          for c in range(a+gap[1],4) for d in range(c+1-gap[2])]
    for idx in range(5):
        events=[r+(0,) for r in rows]
        counts=Counter(r[idx] for r in events)
        mass=Counter()
        for r in events:
            for i in range(4):
                mass[i,r[i],r[1]<r[2]]+=F(1,len(counts)*counts[r[idx]])
        best=max(sum(max(mass[i,u,0],mass[i,u,1]) for u in range(4)) for i in range(4))
        for i in range(4):
            for mask in range(16):
                loss=best-sum(mass[i,u,(mask>>u)&1] for u in range(4))
                regret[i,mask]=max(regret[i,mask],loss)
print(min((v,k) for k,v in regret.items()))
```
