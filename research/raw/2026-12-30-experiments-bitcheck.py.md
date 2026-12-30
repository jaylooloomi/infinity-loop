```python
"""Direct enumeration of labelled locations and signs, no gap recursion."""
from itertools import combinations
from collections import Counter,defaultdict
for n in (12,14,21):
    by=defaultdict(Counter)
    for m in combinations(range(n),4):
        key=min(tuple(sorted((s*x+j)%n for x in m)) for s in (1,-1) for j in range(n))
        signs=[1]*n
        summary=[]
        for t in range(n):
            signs=signs[-1:]+signs[:-1]
            for i in m:signs[i]*=-1
            summary.append(signs.count(1)//2%2)
        by[tuple(summary)][key]+=1
    print(n,len(by),sum(len(c)==1 for c in by.values()),sum(max(c.values()) for c in by.values()))
```
