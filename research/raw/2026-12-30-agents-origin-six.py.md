```python
from memory import trace, combinations
from collections import defaultdict
def canonical(m,n):
    return min(tuple(sorted((s*x+k)%n for x in m)) for s in (-1,1) for k in range(n))
for n in range(6,17):
    groups=defaultdict(set)
    for m in combinations(range(n),6):
        if m==canonical(m,n):
            groups[trace(m,n)].add(m)
    print(n,sum(map(len,groups.values())),len(groups))
    for t,g in groups.items():
        if len(g)>1:
            print(t,sorted(g))
            break
```
