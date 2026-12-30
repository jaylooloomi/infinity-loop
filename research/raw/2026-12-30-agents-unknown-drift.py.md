```python
"""Bound continuous maxima of the squared chirp gain by interpolation."""
from itertools import combinations,product
from math import cos,tau,sqrt

def vectors(s):
    return [(2*tau*(x-y), tau*(x-y)*(x+y-9)) for x,y in combinations(s,2)]

def peak(s,w,n):
    v=vectors(s)
    step=.02/n,2*w/n
    values=(.2+.08*sum(cos(a*f+b*k) for a,b in v)
             for f,k in product((.39+i*step[0] for i in range(n+1)),
                                (-w+i*step[1] for i in range(n+1))))
    lo=max(values)
    err=.01*sum((step[0]*a)**2+(step[1]*b)**2 for a,b in v)
    return sqrt(lo),sqrt(lo+err)

for w in (.003,.01):
    ranking=sorted((peak(s,w,12)[0],s) for s in combinations(range(10),5))
    print(w,ranking[:4])
    assert ranking[0][1]==tuple(9-i for i in reversed(ranking[1][1]))
    bounds=peak(ranking[0][1],w,200)
    print(bounds)
    assert bounds[1]<ranking[2][0]
```
