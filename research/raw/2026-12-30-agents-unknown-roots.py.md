```python
from itertools import combinations
from math import cos,pi,sqrt

for k in range(1,6):
    # Squared vector length via pairwise inner products.
    squared=[k+2*sum(cos(2*pi*(x-y)/5) for x,y in combinations(s,2))
             for s in combinations(range(10),k)]
    print(k,sqrt(max(0,min(squared))),sum(x<min(squared)+1e-10 for x in squared))

def gain(s,f):
    return sqrt(max(0,5+2*sum(cos(4*pi*(x-y)*f) for x,y in combinations(s,2))))/5

target=(0,2,3,4,6)
rest=[s for s in combinations(range(10),5) if tuple(x-s[0] for x in s)!=target]
lower=min(max(gain(s,f) for f in (.39,.40,.41)) for s in rest)
gridmax=max(gain(target,.39+i/100000) for i in range(2001))
upper=gridmax+4*pi*sum(abs(x-3) for x in target)/5/200000
print(gridmax,upper,lower)
assert upper<lower
```
