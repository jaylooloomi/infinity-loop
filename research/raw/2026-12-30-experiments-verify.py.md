```python
"""Independent direct simulations. Run with Python 3 from project root."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction

for n in range(4,15,2):
    for k in range(2,n,2):
        curves=set()
        depths=[]
        for m in combinations(range(n),k):
            s=[1]*n
            path=[]
            for step in range(n):
                s=s[-1:]+s[:-1]
                for i in m:
                    s[i]*=-1
                path.append((s.count(1),s[(step+1)%n]))
            curves.add(tuple(x for x,y in path))
            depths.append(tuple(path))
        counts=[Counter(p[:i] for p in depths) for i in range(n)]
        needed=[next(i for i,c in enumerate(counts) if c[p[:i]]==1) for p in depths]
        assert max(needed)==n-2
        if n==12 and k in (4,6):
            print(n,k,len(curves),sum(needed),len(needed))
            assert len(curves)=={4:29,6:46}[k]
            if k==4: assert sum(needed)==3100
# Independent prefix counts for the binary period problem
words={(w*20)[:20] for d in range(1,11) for w in product((0,1),repeat=d)}
cost=0
for i in range(20):
    cost+=sum(c for c in Counter(w[:i] for w in words).values() if c>1)
assert Fraction(cost,len(words))==Fraction(11504,983)
print(len(words),cost)
```
