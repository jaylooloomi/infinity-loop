```python
"""H9b. Compare a two-bit archive with a half-turn count prediction task."""
from even_check import trajectory
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations

data=[]
for marks in combinations(range(12),4):
    h=trajectory(12,marks)
    data.append(h)
assert len(set(data))==29

def utility(times,rows):
    bins=defaultdict(Counter)
    for h in rows:
        bins[tuple(h[t-1]//2%2 for t in times)][h]+=1
    risk=max(F(max(c.values()),c.total()) for c in bins.values())
    error=0
    accuracy=0
    for c in bins.values():
        vals=Counter()
        for h,w in c.items():
            vals[h[-1]]+=w
        avg=F(sum(x*w for x,w in vals.items()),c.total())
        error+=sum(w*(x-avg)**2 for x,w in vals.items())
        accuracy+=max(vals.values())
    return len(bins),risk,error/len(rows),F(accuracy,len(rows))

if __name__=='__main__':
    for rows in [data,set(data)]:
        print('prior',len(rows))
        for times in combinations(range(2,7),2):
            print(times,*utility(times,rows))
    bins=defaultdict(set)
    for h in data:
        bins[tuple(g//2%2 for g in h)].add(h)
    splits=[[len({h[t] for h in b}) for t in range(6)] for b in bins.values()]
    print('full parity, fixed followup, adaptive:',len(bins),list(map(sum,zip(*splits))),sum(map(max,splits)))
    for times in [(2,3),(3,6)]:
        vals=defaultdict(Counter)
        for h in data:
            vals[tuple(h[t-1]//2%2 for t in times)][h[-1]]+=1
        print(times,vals)
```
