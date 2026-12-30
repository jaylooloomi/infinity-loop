```python
from even_check import trajectory
from itertools import combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
n=12
buckets=defaultdict(Counter)
for mark in combinations(range(n),4):
    gaps=tuple((mark[(i+1)%4]-mark[i])%n for i in range(4))
    orbit=min(a[j:]+a[:j] for a in (gaps,gaps[::-1]) for j in range(4))
    summary=tuple(v//2%2 for v in trajectory(n,mark))
    buckets[summary][orbit]+=1
assert sum(map(len,buckets.values()))==29
print(len(buckets),Counter(map(len,buckets.values())))
print('orbit MAP if sets uniform:',F(sum(max(x.values()) for x in buckets.values()),495))
print('exact orbit if sets uniform:',F(sum(sum(x.values()) for x in buckets.values() if len(x)==1),495))
print('biggest bucket:',max(buckets.values(),key=len))
```
