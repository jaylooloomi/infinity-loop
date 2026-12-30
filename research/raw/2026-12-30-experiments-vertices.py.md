```python
"""Independent R06 check by intersecting the nonnegative orthant with
successive hyperplanes. Keep minimal supports. No floating point."""
from math import gcd, factorial
from collections import Counter

def cut(rays,left,right):
    def diff(v):
        return sum(v[i] for i in left)-sum(v[i] for i in right)
    pos,neg,out=[],[],set()
    for v in rays:
        d=diff(v)
        if d==0: out.add(v)
        elif d>0: pos.append((v,d))
        else: neg.append((v,-d))
    for x,a in pos:
        for y,b in neg:
            z=tuple(i*b+j*a for i,j in zip(x,y))
            g=gcd(*z)
            out.add(tuple(k//g for k in z))
    supports={v:frozenset(i for i,x in enumerate(v) if x) for v in out}
    return {v for v,s in supports.items() if not any(t<s for t in supports.values())}

A=tuple(range(4))
B=tuple(range(4,8))
def forms(x,y):
    return [(j,) for j in x]+[y[:2],y[1:3]]
def opposite(r):
    return tuple(i for i in (A if r[0]<4 else B) if i not in r)

start={tuple(int(j==i) for j in range(8)) for i in range(8)}
stats=Counter()
def visit(rays,left,right):
    if not all(any(v[i] for v in rays) for i in range(8)):
        stats['empty']+=factorial(len(left))*2**len(left)
        return
    if not left:
        assert any(all(v[:4]==tuple(v[i] for i in order) for v in rays)
                   for b in (B,B[::-1]) for k in A for order in [b[k:]+b[:k]])
        stats['symmetry']+=1
        return
    for j,r in enumerate(right):
        for f in (r,opposite(r)):
            visit(cut(rays,left[0],f),left[1:],right[:j]+right[j+1:])
if __name__=='__main__':
    visit(cut(start,A,B),forms(A,B),forms(B,A))
    print(stats)
    assert stats=={'empty':44864,'symmetry':1216}
```
