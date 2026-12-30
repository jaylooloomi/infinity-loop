```python
"""H14a. Unobserved outcomes are arbitrary bits, separate from calendar constraints."""
from itertools import product
from fractions import Fraction as F
from collections import Counter

def thresholds(n,y):
    w=max(range(len(y)),key=y.__getitem__)
    assert y.count(y[w])==1
    lost_peak=[]
    uncertain=[]
    for j in range(len(n)):
        if j==w: continue
        for pw,nw,pj,nj in product(range(y[w]+1),range(n[w]-y[w]+1),
                                  range(y[j]+1),range(n[j]-y[j]+1)):
            cap=max(F(pw+nw,n[w]),F(pj+nj,n[j]))
            if y[w]-pw<=y[j]-pj:
                lost_peak.append((cap,j,pw,nw,pj,nj))
            if y[w]-pw<=y[j]+nj:
                uncertain.append((cap,j,pw,nw,pj,nj))
    return min(lost_peak),min(uncertain)
if __name__=='__main__':
    rows=[(b,b<c) for a,b,c,d in product(range(4),repeat=4) if a<=b and a<=c and d<=c]
    n=tuple(Counter(b for b,_ in rows)[i] for i in range(4))
    y=tuple(Counter(b for b,p in rows if p)[i] for i in range(4))
    print(n,y)
    first,second=thresholds(n,y)
    print(first,second)
    assert first[0]==F(2,19) and second[0]==F(1,19)
```
