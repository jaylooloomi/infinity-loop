```python
"""Exact separation certificate. Frequencies in [39/100,41/100]."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import factorial
P=Q(314159265359,10**11)
# Machin formula and alternating series certify pi rounding.
def atan(n):
    return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(12))
assert abs(16*atan(5)-4*atan(239)-P)+Q(20,25*5**25)<Q(1,10**11)
err=Q(1,10**9)
assert Q(22,7)**25/factorial(25)+Q(1,10**11)<err
@lru_cache(None)
def cosine(f,d):
    # Reduce 4*pi*f*d to [-pi,pi].
    cycles=2*f*d
    x=2*P*(cycles-round(cycles))
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(13))
def squared(g,f):
    # Twenty off-diagonal entries, total approximation error < err.
    return (5+2*sum(cosine(f,b-a) for a,b in combinations(g,2)))/25
def test():
    best=(0,2,3,4,6)
    opt={tuple(j+i for j in best) for i in range(4)}
    for g in combinations(range(10),5):
        if g in opt:continue
        assert max(squared(g,Q(m,100)) for m in (39,40,41))-err>Q(11,100)**2
    # Grid spacing .001. Recenter by subtracting year 3.
    L=4*Q(22,7)*Q(sum(abs(j-3) for j in best),5)
    assert max(squared(best,Q(m,1000)) for m in range(390,411))+err<Q(61,1000)**2
    assert Q(61,1000)+L/2000<Q(72,1000)
    print('4 translates < .072, all 248 competitors > .11')
if __name__=='__main__':test()
```
