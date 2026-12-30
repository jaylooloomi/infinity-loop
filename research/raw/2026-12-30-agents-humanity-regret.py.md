```python
"""H11a. Robust decisions, choose one query plus fixed response policy."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
events='ABCD'
models={}
for gaps in product(range(2),repeat=3):
    rows=[(a,b,c,d) for a,b,c,d in product(range(4),repeat=4) if
          b-a>=gaps[0] and c-a>=gaps[1] and c-d>=gaps[2]]
    for j in range(5):
        counts=Counter(r[j] if j<4 else None for r in rows)
        p={r:F(1,len(counts)*counts[r[j] if j<4 else None]) for r in rows}
        assert sum(p.values())==1
        models[gaps,(events+'*')[j]]=p
policies=list(product(range(4),product(range(2),repeat=4)))
def accuracy(policy,p):
    i,decisions=policy
    return sum((w for r,w in p.items() if decisions[r[i]]==(r[1]<r[2])),F(0))
scores={m:{q:accuracy(q,p) for q in policies} for m,p in models.items()}
oracle={m:max(v.values()) for m,v in scores.items()}
regret={q:{m:oracle[m]-v[q] for m,v in scores.items()} for q in policies}
if __name__=='__main__':
    for i in range(4):
        fixed=min((max(regret[q].values()),q) for q in policies if q[0]==i)
        loss,q=fixed
        adaptive=max(oracle[m]-max(scores[m][z] for z in policies if z[0]==i) for m in models)
        print(events[i],loss,q[1],[m for m,v in regret[q].items() if v==loss],adaptive)
    print('scenarios',len(models),'policies',len(policies))
    # Candidate weights discovered with scipy.optimize.linprog.
    # Certificate checked using only rational arithmetic.
    q0,q1=(1,(1,1,0,0)),(1,(1,1,1,0))
    m0,m1=((0,1,1),'A'),((1,0,0),'C')
    assert [q for q in policies if max(regret[q].values())==F(17,90)]==[q0]
    upper=max((42*regret[q0][m]+25*regret[q1][m])/67 for m in models)
    lower=min((33*regret[q][m0]+34*regret[q][m1])/67 for q in policies)
    assert upper==lower
    print('mixed',upper)
```
