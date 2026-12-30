```python
"""Read only one additional total when tagged spins omit antipodal cells."""
from itertools import combinations
from ring import path

def distinction(h,k):
    n=2*h
    all_t=set(range(2,h))
    count=0
    for z in combinations([i for i in range(1,n) if i!=h],k-1):
        a,b=(path(n,set(z)|{i},h-1) for i in (0,h))
        d=[x-y for x,y in zip(a,b)]
        assert d[h-1]%4==2
        assert all((d[t]+d[h-t])%4==2 for t in range(1,h))
        all_t.intersection_update(t for t in range(2,h) if d[t])
        count+=1
    print(h,k,count,sorted(all_t))
if __name__=='__main__':
    for h in range(3,12,2):
        for k in range(2,h,2):
            distinction(h,k)
    total=0
    for n in range(8,41,2):
        for i,j in combinations(range(2,n//2),2):
            a,b=(path(n,{0,1,i+s,j+s},n//2) for s in (0,1))
            assert [(t,abs(x-y)) for t,(x,y) in enumerate(zip(a,b)) if x!=y]==[(i,2),(j,2)]
            total+=1
    print('Origin',total)
```
