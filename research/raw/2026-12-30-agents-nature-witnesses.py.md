```python
"""Single-total obstructions for two antipodal tracers."""
from itertools import combinations
from collections import Counter
from ring import path

def make(h,k,t):
    assert 4<=k<=2*h-4 and k%2==0 and h%2==1 and 1<=t<=h-2
    m=h//2
    l=min(k,2*h-k)
    if t<=m:
        left=[(-1)**min(i,(l-2)//2) for i in range(m)]
        a=left+[1]+[-x for x in reversed(left)]
    elif l==h-1:
        j=1 if t%2 else 2
        a=[(-1)**(i+(i>=j)) for i in range(h)]
    else:
        left=[1,-1]+[(-1)**min(i,(l-4)//2) for i in range(m-2)]
        a=left+[1]+[-x for x in reversed(left)]
        a[-2]=-1
    assert a[0]==-a[-1] and sum(a[:t])+sum(a[-t:])==0
    z={i for i in range(1,h) if a[i]!=a[i-1]}
    assert len(z)==l-1
    if k>h:
        z=set(range(2*h))-{0,h}-z
    return z|{0},z|{h}

def check_origin(n):
    def orbit(m):
        return min(tuple(sorted((z*i+j)%n for i in m)) for z in (1,-1) for j in range(n))
    found=set()
    for m in combinations(range(n),4):
        dist=Counter(min(j-i,n-j+i) for i,j in combinations(m,2))
        blank=not any(v%2 for v in dist.values())
        assert blank==all(g//2%2==n//2%2 for g in path(n,m,n))
        if blank:
            found.add(orbit(m))
    expected=set()
    if n%2==0:
        expected.update(orbit((0,j,n//2,n//2+j)) for j in range(1,n//2))
    if n%7==0:
        expected.add(orbit((0,n//7,2*n//7,4*n//7)))
    assert found==expected
    print(n,sorted(found))

if __name__=='__main__':
    count=0
    for h in range(5,26,2):
        for k in range(4,2*h-3,2):
            for t in range(1,h-1):
                a,b=make(h,k,t)
                ga,gb=(path(2*h,z,h-1) for z in (a,b))
                assert len(a)==len(b)==k and a^b=={0,h}
                assert ga[t]==gb[t] and ga[-1]!=gb[-1]
                count+=1
    print(count)
    check_origin(14)
    check_origin(21)
```
