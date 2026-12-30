```python
"""Independent DP by sets of candidate indices, minimizing mean reads."""
from fractions import Fraction
from functools import lru_cache
from period import sequences


def cost(p):
    seq=list(sequences(p))
    end=2*p-2
    inf=end*len(seq)+1
    @lru_cache(None)
    def solve(ids,t):
        if len(ids)==1:
            return 0,0
        if len({seq[i][t:end] for i in ids})<len(ids):
            return inf,inf
        child=[tuple(i for i in ids if seq[i][t]==b) for b in '01']
        skip=solve(ids,t+1)
        if not all(child):
            return skip
        left,right=(solve(s,t+1) for s in child)
        return min(skip[0],1+max(left[0],right[0])),min(skip[1],len(ids)+left[1]+right[1])
    worst,total=solve(tuple(range(len(seq))),0)
    solve.cache_clear()
    return worst,Fraction(total,len(seq))


if __name__=='__main__':
    for p in range(3,10):
        print(p,*cost(p))
```
