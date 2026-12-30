```python
"""Exact sampling masks on infinite periodic sequences via finite observations."""
from itertools import combinations
from functools import lru_cache
from math import gcd
from period import sequences


def threshold(p,d):
    return max(a+b-gcd(a,b) for a in range(1,p+1) if d%a==0
               for b in range(1,p+1) if d%b==0)


def traces(p,d):
    # Each phase stream has period <=p. First 2p samples decide equality.
    words=list(sequences(p).values())
    return [tuple(''.join(w[(j+k*d)%len(w)] for k in range(2*p))
                  for j in range(d)) for w in words]


def separates(rows,mask):
    return len({tuple(r[j] for j in mask) for r in rows})==len(rows)


def adaptive(rows):
    @lru_cache(None)
    def best(ids):
        if len(ids)<=1:
            return 0
        bound=len(rows[0])+1
        for j in range(len(rows[0])):
            groups={}
            for i in ids:
                groups.setdefault(rows[i][j],[]).append(i)
            if len(groups)>1:
                bound=min(bound,1+max(best(tuple(v)) for v in groups.values()))
        return bound
    return best(tuple(range(len(rows))))


if __name__=='__main__':
    for p in range(1,9):
        for d in range(1,13):
            n=threshold(p,d)
            rows=traces(p,d)
            assert separates(rows,range(n))
            assert not any(separates(rows,mask)
                           for mask in combinations(range(d),n-1))
    print('96 fixed-phase cases passed')
    for p,d in [(3,6),(4,12),(5,12),(6,12),(6,10),(7,12)]:
        print(p,d,threshold(p,d),adaptive(traces(p,d)))
```
