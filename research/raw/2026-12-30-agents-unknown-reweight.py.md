```python
"""Cross-check Humanity's calendar priors under weak date precedence."""
from fractions import Fraction
from collections import Counter
from itertools import product


for gap in (1,0):
    histories=[(a,b,c,d) for a,b,c,d in product(range(4),repeat=4)
               if a+gap<=b and a+gap<=c and d+gap<=c]
    n=Counter(h[2] for h in histories)
    weight={h:Fraction(1,len(n)*n[h[2]]) for h in histories}
    for i in range(4):
        votes=Counter()
        sums=Counter()
        for h,w in weight.items():
            votes[h[i],h[1]<h[2]]+=w
            sums[h[i]]+=w
        print(gap,len(histories),'ABCD'[i],sum(max(votes[t,True],votes[t,False])
              for t in sums),max(w/sums[h[i]] for h,w in weight.items()))
```
