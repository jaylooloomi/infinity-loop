```python
"""Compare equal mass per distinct trajectory A vs per minimal period B."""
from period import sequences
from collections import Counter
from fractions import Fraction


def lcp(a,b):
    return next(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)


def run(p):
    w=sequences(p)
    order=sorted(w)
    depth=dict.fromkeys(order,0)
    for a,b in zip(order,order[1:]):
        n=lcp(a,b)+1
        depth[a]=max(depth[a],n)
        depth[b]=max(depth[b],n)
    if p<=7:
        for a in w:
            assert depth[a]==1+max(lcp(a,b) for b in w if a!=b)
    size=Counter(map(len,w.values()))
    total=Counter()
    for seq,word in w.items():
        total[len(word)]+=depth[seq]
    A=Fraction(sum(depth.values()),len(w))
    B=sum(Fraction(total[k],size[k]) for k in size)/p
    assert max(depth.values())==2*p-2
    print(p,len(w), round(float(A),6), round(float(B),6), sorted(Counter(depth.values()).items()))
    if p==10:
        print(A,B,{k:total[k]/size[k] for k in size})


if __name__=='__main__':
    for p in (3,4,5,6,7,8,10,12,14,16):
        run(p)
```
