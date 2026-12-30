```python
from itertools import combinations
from ring import path

def test(n,k):
    h=n//2
    records=[(m,tuple(path(n,set(m),h))) for m in combinations(range(n),k)]
    def distinct(d,t):
        mask = {i%n for i in range(1,t+1)}|{(i+d)%n for i in range(1,t+1)}
        seen=set()
        for m,g in records:
            key = tuple(i for i in m if i in mask),g[:t+1]
            if key in seen:
                return False
            seen.add(key)
        return True
    assert distinct(h,h)
    return [d for d in range(1,h+1) if distinct(d,h-1)]

if __name__=="__main__":
    from math import comb
    count=0
    for n in range(2,17):
        for k in range(1,n):
            h=n//2
            opt=test(n,k)
            assert opt==([h] if n%4==2 and k%2==0 else [])
            if opt:
                # Even one fewer step cannot suffice at the surviving spacing.
                obs={(tuple(i for i in m if i%h not in (0,h-1)),
                      tuple(path(n,m,h-2))) for m in combinations(range(n),k)}
                assert len(obs)<comb(n,k)
                print(n,k,opt)
            count+=1
    print("tested",count)
    g={tuple(path(12,m,6)) for m in combinations(range(12),4)}
    print("Origin",len(g),[(t,len({p[:t]+p[t+1:] for p in g})) for t in range(2,7)])
```
