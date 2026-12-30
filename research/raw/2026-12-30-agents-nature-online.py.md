```python
"""Common-prefix online obstructions and direct peer checks."""
from ring import path
from itertools import combinations
from collections import Counter,defaultdict

def make(h,k,t):
    m=h//2
    l=min(k,2*h-k)
    if l==h-1:
        j=h-1 if t%2 else h-2
        a=[(-1)**(i+(i>=j)) for i in range(h)]
    else:
        left=[1,-1]+[-(-1)**min(i,(l-4)//2) for i in range(m-2)]
        a=left+[1]+[-x for x in reversed(left)]
        if t>m:
            a[-2]=-1
    z={i for i in range(1,h) if a[i]!=a[i-1]}
    if k>h:
        z=set(range(2*h))-{0,h}-z
    return z|{0},z|{h}

def online():
    count=0
    for h in range(5,26,2):
        for k in range(4,2*h-3,2):
            reference=make(h,k,h-2)[0]
            for t in range(1,h-1):
                a,b=make(h,k,t)
                visible=set(range(1,t+1))|set(range(h+1,h+t+1))
                assert a&visible==b&visible==reference&visible
                assert len(a)==len(b)==k and a^b=={0,h}
                assert path(2*h,a,t)[t]==path(2*h,b,t)[t]
                count+=1
    print(count)

def check(n):
    pools=defaultdict(set)
    scores=defaultdict(Counter)
    for m in combinations(range(n),4):
        g=tuple(path(n,m,n//2))
        key=tuple(v//2%2 for v in g)
        pools[key].add(g)
        if n==12:
            s=1
            spins=[]
            for i in range(n):
                s*=(-1 if i in m else 1)
                spins.append(s)
            c=[sum(spins[i]==spins[(i+6)%n] for i in range(j,n,3)) for j in range(3)]
            assert key[3]==(3-c.count(4))%2 and key[6]==c.count(2)%2
            scores[key[3],key[6]][g[6]]+=1
    if scores:
        print(scores,sum(max(v.values()) for v in scores.values()))
    for k,gs in pools.items():
        best=max(len({x[t] for x in gs}) for t in range(2,n//2+1))
        if best<len(gs): print(n,k,sorted(gs),best)
    print(n,sum(map(len,pools.values())),sum(max(len({x[t] for x in gs}) for t in range(2,n//2+1)) for gs in pools.values()))

if __name__=='__main__':
    online()
    check(12)
    check(14)
```
