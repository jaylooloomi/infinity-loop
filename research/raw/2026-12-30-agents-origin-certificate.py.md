```python
"""Exact exhaustive proof for positive four-gap rings. Python 3, no dependencies."""
from itertools import permutations, product
from math import gcd
from collections import Counter
from functools import lru_cache

def combine(x,y,a=1,b=1):
    return tuple(a*u+b*v for u,v in zip(x,y))

def simple(x):
    g=gcd(*x)
    return tuple(v//g for v in x) if g>1 else x

def reduce_row(x,basis):
    for i,row in basis:
        if x[i]:
            x=simple(combine(x,row,row[i],-x[i]))
    return x

def add(basis,x):
    x=reduce_row(x,basis)
    if not any(x):
        return basis
    if min(x)>=0 or max(x)<=0:
        return None
    i=next(k for k,v in enumerate(x) if v)
    if x[i]<0:
        x=tuple(-v for v in x)
    return basis+((i,x),)

def positive(rows):
    # Strict Fourier-Motzkin on the eight reduced coordinate forms > 0.
    rows=set(rows)
    while rows:
        if any(max(r)<=0 for r in rows):
            return False
        i=next(j for j in range(8) if any(r[j] for r in rows))
        pos=[r for r in rows if r[i]>0]
        neg=[r for r in rows if r[i]<0]
        rows={r for r in rows if not r[i]} | {
            simple(combine(p,q,-q[i],p[i])) for p in pos for q in neg}
    return True

E=tuple(tuple(int(i==j) for i in range(8)) for j in range(8))
A,B=E[:4],E[4:]
def diag(g):
    return (combine(g[0],g[1]),combine(g[1],g[2]))
L,R=A+diag(B),B+diag(A)
N=(1,1,1,1,0,0,0,0)
base=add((),(1,1,1,1,-1,-1,-1,-1))
matches={(i,j,f):combine(l,r,1,-1) if not f else combine(combine(l,r),N,1,-1)
         for i,l in enumerate(L) for j,r in enumerate(R) for f in (0,1)}
@lru_cache(None)
def classify(basis):
    v=[reduce_row(e,basis) for e in E]
    if not positive(v):
        return 'infeasible'
    # Reductions may multiply coordinates by different positive scales.
    for h in (B,B[::-1]):
        for k in range(4):
            if all(not any(reduce_row(combine(a,b,1,-1),basis))
                   for a,b in zip(A,h[k:]+h[:k])):
                return 'symmetry'
    raise AssertionError(basis)

if __name__=='__main__':
    stats=Counter()
    for p in permutations(range(6)):
        for flags in product((0,1),repeat=6):
            basis=base
            for i,j in enumerate(p):
                basis=add(basis,matches[i,j,flags[i]])
                if basis is None:
                    break
            stats['one-sided' if basis is None else classify(basis)]+=1
    assert sum(stats.values())==46080
    print(stats)
```
