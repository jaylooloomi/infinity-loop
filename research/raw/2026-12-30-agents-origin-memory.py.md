```python
from itertools import combinations
from collections import Counter
from math import comb

# Count indistinguishable marker arrangements using parity of sliding windows.
def trace(m,n=12):
    return tuple(sum(sum((i+j)%n in m for j in range(t))%2==0
                     for i in range(n)) for t in range(1,n+1))
if __name__=="__main__":
    n=12
    rows=[trace(m) for m in combinations(range(n),4)]
    assert sum(r[5]==12 for r in rows)==comb(6,2)
    for t in range(1,n+1):
        print(t,len(set(r[:t] for r in rows)),max(Counter(r[:t] for r in rows).values()))
```
