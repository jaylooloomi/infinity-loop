```python
"""Recover one strict relation B<C with one exact date on a finite calendar."""
from itertools import product
from fractions import Fraction
from collections import Counter


for days in (3,4,5):
    histories=[(a,b,c,d) for a,b,c,d in product(range(days),repeat=4)
               if a<b and a<c and d<c]
    print('days',days,'N',len(histories))
    for i in range(4):
        groups=Counter((h[i],h[1]<h[2]) for h in histories)
        size=Counter(h[i] for h in histories)
        accuracy=sum(max(groups[t,True],groups[t,False]) for t in size)
        print('ABCD'[i],dict(size),Fraction(accuracy,len(histories)),Fraction(1,min(size.values())))
```
