```python
"""Start a tagged spin at 0, then measure its sign and global counts."""
from itertools import combinations, accumulate
from operator import mul
from collections import Counter
from ring import path

def outcomes(m):
    signs = tuple(accumulate((-1 if i%12 in m else 1 for i in range(1,13)),mul))
    return signs, tuple(path(12,m,12)[1:])

records = {m:outcomes(m) for m in combinations(range(12),4)}
for mode in ('trace','joint','trace+full'):
    means = 0
    print(mode)
    for t in range(12):
        obs = Counter((s[:t], g[:{'trace':0,'joint':t,'trace+full':12}[mode]]) for s,g in records.values())
        unresolved = 495 - sum(n==1 for n in obs.values())
        means += unresolved
        print(t,len(obs),unresolved,max(obs.values()))
    print('mean',means,'/495',means/495)
seen = {}
for m,(s,g) in records.items():
    key = s[:9],g
    if key in seen:
        print("tie",seen[key],m,key)
        break
    seen[key]=m
A,B=(0,1,2,3,5,7),(0,1,2,4,8,9)
print("Origin", outcomes(A), outcomes(B))
assert outcomes(A)[1]==outcomes(B)[1]
assert all({(q*i+h)%12 for i in A}!=set(B) for q in [1,-1] for h in range(12))
for n in range(4,22,2):
    j = n//2
    for k in range(2,n,2):
        base = {j-1}
        for i in range(1,k//2):
            base.update([i,n-2-i])
        a,b = base|{0},base|{n-2}
        assert len(a)==len(b)==k and a!=b
        assert path(n,a,n)==path(n,b,n)
        for m in (a,b):
            s = list(accumulate((-1 if i in m else 1 for i in range(1,n)),mul,initial=1))
            known = sum(s[i]*s[i+j] for i in range(j-1))
            assert (path(n,m,j)[-1]-j-known)*s[j-1]==s[-1]
print('45 tight examples verified')
```
