```python
"""Independent check of adaptive exact reading after full parity summary."""
from itertools import combinations
from collections import defaultdict
from math import prod


for n in (12,14):
    buckets=defaultdict(set)
    for marks in combinations(range(n),4):
        s=[(-1 if i in marks else 1) for i in range(n)]*2
        curve=tuple(sum(prod(s[i:i+t])==1 for i in range(n)) for t in range(2,n//2+1))
        buckets[tuple(x//2%2 for x in curve)].add(curve)
    best=lambda b:max(len(set(col)) for col in zip(*b))
    print(n,sum(map(len,buckets.values())),sum(map(best,buckets.values())))
```
