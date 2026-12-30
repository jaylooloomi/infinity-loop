```python
"""Test R06 sharp joint bound and the signed-gap curvature relation."""
from itertools import combinations, accumulate
from operator import mul
from ring import path

groups, cases, checks, half = 0,0,0,0
for n in range(2,15):
    for k in range(1,n):
        limit=n-1-int(n%2==0 and k%2==0)
        observations=set()
        earlier=set()
        for m in combinations(range(n),k):
            cases+=1
            g=tuple(path(n,set(m),n))
            s=tuple(accumulate((-1 if i in m else 1 for i in range(1,n)),mul,initial=1))
            observations.add((s[:limit+1],g[:limit+1]))
            earlier.add((s[:limit],g[:limit]))
            if n%2==0 and k%2==1:
                assert g[n//2]==n//2
            if k==4:
                for t in range(1,n//2+1):
                    w=sum((-1)**(j-i+1) for i,j in combinations(range(4),2)
                          if min(m[j]-m[i],n-m[j]+m[i])==t)
                    assert g[t-1]-2*g[t]+g[t+1]==(4 if t*2==n else 2)*w
                    checks+=1
                    half+=2*t==n
        from math import comb
        assert len(earlier)<comb(n,k)==len(observations)
        groups+=1
print(groups,cases,checks,half)
```
