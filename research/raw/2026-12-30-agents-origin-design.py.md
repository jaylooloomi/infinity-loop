```python
"""Minimum worst-case adaptive depth and fixed designs for exact counts."""
from itertools import combinations
from functools import lru_cache
from collections import defaultdict
from omit import cases,curve

def design(n):
    rows=tuple(curve(g) for g in cases(n))
    T=range(2,n//2+1)
    fixed=next(J for k in range(len(T)+1) for J in combinations(T,k)
               if len({tuple(r[i] for i in J) for r in rows})==len(rows))
    @lru_cache(None)
    def depth(S):
        if len(S)==1:return 0,None
        scores=[]
        for t in T:
            parts=defaultdict(list)
            for i in S:parts[rows[i][t]].append(i)
            if len(parts)>1:
                scores.append((1+max(depth(tuple(v))[0] for v in parts.values()),t))
        return min(scores)
    return len(rows),fixed,depth(tuple(range(len(rows))))
if __name__=='__main__':
    for n in range(6,21):
        print(n,design(n))
```
