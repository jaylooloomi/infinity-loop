```python
"""R08 direct parity of moving windows. One mark anchored at zero."""
from itertools import combinations
def trajectory(n,marks):
    bits=sum(1<<i for i in marks)
    parity=0
    keep=(1<<n)-1
    out=[]
    for t in range(1,n//2+1):
        parity ^= bits
        out.append(n-parity.bit_count())
        bits=(bits>>1)|((bits&1)<<(n-1))
    return tuple(out)
if __name__=='__main__':
    for n in range(6,42,2):
        records={trajectory(n,(0,)+S) for S in combinations(range(1,n),3)}
        req={t for t in range(2,n//2+1) if
             len({h[:t-1]+h[t:] for h in records})<len(records)}
        assert req=={t for t in range(2,n//2+1) if 2*t==n or 4*t==n or (n,t)==(8,3)}
        print(n,sorted(req))
    for n in range(8,41):
        for i,j in combinations(range(2,n//2),2):
            a=trajectory(n,[0,1,i,j])
            b=trajectory(n,[0,1,i+1,j+1])
            diff={k+1:x-y for k,(x,y) in enumerate(zip(a,b)) if x!=y}
            assert set(diff)=={i,j} and set(map(abs,diff.values()))=={2},(n,i,j,diff)
```
