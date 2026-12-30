```python
"""H10b. Predict B<C, adversary guesses the whole calendar, queries fixed."""
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as F
events='ABCD'
rows=[r for r in product(range(4),repeat=4) if r[0]<r[1] and r[0]<r[2] and r[3]<r[2]]
assert len(rows)==31
def prior(index):
    if index is None:
        return {r:F(1,len(rows)) for r in rows}
    counts=Counter(r[index] for r in rows)
    return {r:F(1,len(counts)*counts[r[index]]) for r in rows}
def score(p,i):
    assert sum(p.values())==1
    bins=defaultdict(list)
    for r,w in p.items():
        bins[r[i]].append((r,w))
    accuracy=0
    risks={}
    for day,v in bins.items():
        total=sum(w for _,w in v)
        yes=sum(w for r,w in v if r[1]<r[2])
        accuracy+=max(yes,total-yes)
        risks[day]=max(w for _,w in v)/total
    return accuracy,max(risks.values()),tuple(k for k,v in risks.items() if v==max(risks.values()))
if __name__=='__main__':
    for j in (None,0,1,2,3):
        print('balance',events[j] if j is not None else 'none')
        for i in range(4):
            print(events[i],*score(prior(j),i))
    original=rows
    rows=[r for r in product(range(4),repeat=4) if r[0]<=r[1] and r[0]<=r[2] and r[3]<=r[2]]
    print('weak',len(rows))
    for j in (None,2):
        for i in range(4):
            print(j,events[i],*score(prior(j),i))
    rows=original
```
