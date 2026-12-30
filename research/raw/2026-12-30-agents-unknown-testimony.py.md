```python
"""Upstream truth = 0. 1 indicates error. Exact probabilities in tenths."""
from itertools import product
from fractions import Fraction
from math import prod


def errors(same, second=2, other=2, biased=2):
    total = 0
    for a,b,x,y,z in product(range(2), repeat=5):
        rates = (2,other,2,second if a==0 else biased,2)
        if (a^x)+(a^y)+((a if same else b)^z)>=2:
            total += prod(q if bit else 10-q for bit,q in zip((a,b,x,y,z),rates))
    return Fraction(total,10**5)


if __name__=='__main__':
    for case in ({},{'second':3,'biased':3},{'second':3},{'other':3}):
        print(case, [float(errors(s,**case)) for s in (True, False)])
```
