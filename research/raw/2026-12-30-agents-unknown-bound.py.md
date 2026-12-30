```python
"""Small-p exhaustive part of the proof. Second check uses prefix classes."""
from collections import Counter
from fractions import Fraction
from period import sequences


for p in range(1,14):
    words=sequences(p)
    N=len(words)
    assert N>=2**(p+1)-2-7*2**(p/2)
    E=Fraction()
    for m in range(2*p):
        sizes=Counter(seq[:m] for seq in words)
        unresolved=N-sum(value==1 for value in sizes.values())
        if m<p:
            assert unresolved==N
        if m==p:
            assert N-unresolved >= 2**p/8
        if m>=p:
            assert unresolved*3*2**m < 8*4**p
        E+=Fraction(unresolved,N)
    print(p,N,E-p)
    assert E-p<Fraction(7,3)
```
