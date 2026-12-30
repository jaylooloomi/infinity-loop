```python
"""One exact read after the parity summary. Equal prior on symmetry classes."""
from bit import groups,curve
from collections import Counter
def run(n):
    pools=[[curve(g) for g in v] for v in groups(n).values()]
    T=range(2,n//2+1)
    def score(pool,t):
        counts=Counter(x[t] for x in pool)
        return len(counts),sum(c==1 for c in counts.values())
    table=[[score(pool,t) for t in T] for pool in pools]
    fixed=[sum(a for a,b in col) for col in zip(*table)]
    adaptive=sum(max(a for a,b in row) for row in table)
    ceiling=sum(map(len,pools))
    # Maximise correct guesses and number of uniquely resolved classes separately.
    unique=sum(max(b for a,b in row) for row in table)
    return ceiling,len(pools),max(fixed),adaptive,unique,[t for t,k in zip(T,fixed) if k==max(fixed)]
if __name__=='__main__':
    for n in range(6,41):
        print(n,*run(n))

if __name__=='__main__':
    for k in range(1,21):
        h=7*k
        n=2*h
        extra=curve((2*k,2*k,4*k,6*k))
        assert all(extra[t]==6*k for t in range(2*k,6*k+1))
        pool=[curve((a,h-a,a,h-a)) for a in range(1,h//2+1)]
        assert all(all(r[t]==n-4*min(t,h-t,a) for t in range(h+1))
                   for a,r in enumerate(pool,1))
        assert not any(len(set(v))==len(pool)+1 for v in zip(*pool,extra))
        assert len({(r[h//2],r[h]) for r in pool+[extra]})==len(pool)+1
    print('empty summary tests passed')
```
