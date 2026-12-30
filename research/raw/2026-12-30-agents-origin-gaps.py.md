```python
"""R06: for four cyclic gaps a,b,c,d, signed pair distances encode
the autocorrelation of the discrete derivative of the spin sequence.
An equality of signatures implies equal curves (check against direct counts).
"""
from math import comb
from collections import Counter
def key(g):
    a,b,c,d=g
    n=sum(g)
    fold=lambda i:min(i,n-i)
    weights=Counter(map(fold,(a,b,c,d)))
    weights.subtract(map(fold,(a+b,b+c)))
    return tuple(sorted((k,v) for k,v in weights.items() if v))
def cases(n):
    for a in range(1,n//4+1):
        for b in range(a,n):
            for c in range(a,n-a-b+1):
                d=n-a-b-c
                if d<b: break
                g=(a,b,c,d)
                if min(h[i:]+h[:i] for h in (g,g[::-1]) for i in range(4))==g:
                    yield g
if __name__=="__main__":
    for n in range(4,81):
        seen={}
        for g in cases(n):
            s=key(g)
            if s in seen:
                print(n,seen[s],g)
                raise SystemExit
            seen[s]=g
        # Burnside: identity, half turn, two quarter turns, and reflections.
        reflections = n*comb(n//2,2) if n%2==0 else n*comb((n-1)//2,2)
        fixed = comb(n,4)+reflections
        if n%2==0: fixed+=comb(n//2,2)
        if n%4==0: fixed+=n//2
        assert len(seen)*2*n==fixed
        if n%10==0: print(n,len(seen))
```
