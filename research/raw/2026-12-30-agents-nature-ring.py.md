```python
"""Kac ring: each tick moves all spins clockwise, flipping on marked arrivals."""
from collections import Counter
from itertools import combinations
from math import comb

def path(n, marks, ticks):
    x = [1]*n
    counts = [n]
    for _ in range(ticks):
        x = [-x[i-1] if i in marks else x[i-1] for i in range(n)]
        counts.append(x.count(1))
    return counts

if __name__ == '__main__':
    n = 12
    paths = {m:path(n, set(m), n) for m in combinations(range(n), 4)}
    assert len(paths) == comb(n,4)
    assert all(p[-1]==n and p[1]==8 for p in paths.values())
    print("plus at t=6", sorted(Counter(p[6] for p in paths.values()).items()))
    print("reaches 6", sum(6 in p for p in paths.values()))
    print("first return", sorted(Counter(p.index(n,1) for p in paths.values()).items()))
    for m in [(0,1,2,3),(0,3,6,9)]:
        print(m, paths[m])
    curves = set(map(tuple,paths.values()))
    assert all(p==p[::-1] for p in curves)
    print("prefix counts", [len({p[:t+1] for p in curves}) for t in range(7)])
    print("ambiguous", sorted(p[6] for p in curves if p[:6]==(12,8,4,2,4,8)))
```
