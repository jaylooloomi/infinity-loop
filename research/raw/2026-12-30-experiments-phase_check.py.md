```python
from itertools import combinations,product
from math import gcd,lcm
def minimum(p,d):
    # Directly compare sampled infinite periodic words over a common period.
    n=lcm(*range(1,p+1))
    words={bits*(n//k) for k in range(1,p+1) for bits in product('01',repeat=k)}
    u=gcd(n,d)
    # A d-step stream visits exactly one residue mod u in each period.
    views=[tuple(w[j::u] for j in range(u)) for w in words]
    for k in range(1,u+1):
        for js in combinations(range(u),k):
            if len({tuple(v[j] for j in js) for v in views})==len(words):
                return k
for p in range(1,7):
    for d in range(1,13):
        ds=[i for i in range(1,p+1) if d%i==0]
        assert minimum(p,d)==max(a+b-gcd(a,b) for a in ds for b in ds)
print('72 phase cases passed')
```
