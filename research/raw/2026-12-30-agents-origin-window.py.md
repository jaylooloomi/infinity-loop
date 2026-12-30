```python
"""R14. Read years are ordinary visits. All other years are paired controls."""
from cmath import exp
from itertools import combinations
from math import tau,pi,sin
def grid(width,N=400):
    return [[exp(2j*tau*j*(.4+width*(2*i/N-1))) for j in range(10)] for i in range(N+1)]
def gain(years,row):
    return abs(sum(row[j] for j in years))/len(years)
def bias(years,f):
    x=tau*f*14/365
    factor=sin(2*x)/(2*x)-(sin(x)/x)**2
    return abs(factor)*gain(years,[exp(2j*tau*j*f) for j in range(10)])
def rank(width,N=400):
    rows=grid(width,N)
    return sorted((max(gain(y,row) for row in rows),y) for y in combinations(range(10),5))
if __name__=='__main__':
    exact=grid(0,1)[0]
    for m in range(1,10):
        all_y=list(combinations(range(10),m))
        low=min(gain(y,exact) for y in all_y)
        best=[y for y in all_y if abs(gain(y,exact)-low)<1e-10]
        print(m,round(low,8),len(best),best[0])
        if m==5: assert len(best)==32
    for w in (.005,.01,.02):
        r=rank(w)
        opt=[y for v,y in r if v<r[0][0]+1e-10]
        print(w,r[0],opt,'next',r[len(opt)],'nonbalanced',min((v,y) for v,y in r if gain(y,exact)>1e-10))
    for y in [(0,1,2,3,4),(0,2,4,6,8),(0,1,5,6,7)]:
        print(y,max(gain(y,row) for row in grid(.01)),bias(y,.4),bias(y,1.4))
```
