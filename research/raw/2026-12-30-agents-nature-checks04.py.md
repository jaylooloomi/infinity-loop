```python
"""Verify other predictions independently of simulator code."""
from fractions import Fraction as F
from itertools import product
from math import prod
for parent in [(0,1,2), (0,0,1), (0,0,0)]:
    err = F()
    for state in product((1,-1), repeat=6):
        outputs = [state[p]*state[3+i] for i,p in enumerate(parent)]
        if sum(outputs) < 0:
            err += prod(F(4 if v==1 else 1,5) for v in state)
    print(parent, err, float(err))
print('fresh flips',float(((1+F(1,3)**12)/2)**12))
```
