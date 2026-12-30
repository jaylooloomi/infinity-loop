```python
from collections import defaultdict,Counter
from gaps import cases
from omit import curve
from itertools import combinations

def odd(g):
    n=sum(g)
    m=[sum(g[:i]) for i in range(4)]
    distances=[min(b-a,n-b+a) for a,b in combinations(m,2)]
    return tuple(t for t,v in sorted(Counter(distances).items()) if v%2 and 2*t<n)

def groups(n):
    classes=defaultdict(list)
    for g in cases(n):
        y=tuple((x//2)%2 for x in curve(g))
        recovered=tuple(t for t in range(1,n//2) if y[t-1]!=y[t+1])
        # For odd n, the last pair of equal values is across the midpoint.
        if n%2 and y[-2]!=y[-1]: recovered+=(n//2,)
        assert recovered==odd(g)
        classes[recovered].append(g)
    return classes
if __name__=='__main__':
    for n in range(6,41):
        c=groups(n)
        print(n,sum(map(len,c.values())),len(c),max(map(len,c.values())),len(c.get((),[])))
        if n in (11,12,13):print(max(c.items(),key=lambda i:len(i[1])),c.get(()))

def orbit_count(g):
    n=sum(g)
    m=[sum(g[:i]) for i in range(4)]
    return len({tuple(sorted((s*x+k)%n for x in m)) for k in range(n) for s in (-1,1)})

if __name__=='__main__':
    from math import comb
    for n in range(6,61):
        c=groups(n)
        assert len(c.get((),[]))==(n//4 if n%2==0 else 0)+int(n%7==0)
        if n in (12,14,21):
            guess=sum(max(orbit_count(g) for g in v) for v in c.values())
            singleton=sum(len(v)==1 for v in c.values())
            print(n,'class sizes',Counter(map(len,c.values())),'unique',singleton,
                  'weighted success',guess,comb(n,4), 'empty',c.get(()))
```
