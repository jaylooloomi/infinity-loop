```python
"""R15 phase-only model. Not a stationary-amplitude variance formula."""
from itertools import combinations
from cmath import exp
from math import tau
def table(width,steps=40):
    rows=[]
    for i in range(steps+1):
        f=.39+.02*i/steps
        for k in range(steps+1 if width else 1):
            slope=width*(2*k/steps-1)
            rows.append(tuple(exp(2j*tau*(f*(j-4.5)+.5*slope*(j-4.5)**2)) for j in range(10)))
    return rows
def scan(width,steps=40):
    rows=table(width,steps)
    res=[]
    for g in combinations(range(10),5):
        v=max(abs(sum(row[j] for j in g))/5 for row in rows)
        res.append((v,g))
    return sorted(res)
if __name__=='__main__':
    for w in (0,.001,.003,.005,.01):
        result=scan(w)
        print(w,[(round(v,7),g) for v,g in result[:5]])
```
