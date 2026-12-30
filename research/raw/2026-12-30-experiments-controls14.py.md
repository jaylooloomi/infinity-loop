```python
"""Cross-check a one-peak protocol, a lost calendar peak and noisy OR."""
from math import floor,tau,sqrt
from itertools import product
from fractions import Fraction as F
T=tau/sqrt(9.8)*1000
# independent checks using the supplied numerical delay, rounded outwards
for d in (2.07395,2.07397):
    for start in (2.513405,4.513405):
        assert (floor((start+5*T)/10),floor((start+5*T+d)/10))==(1003,1004)
H=[(a,b,c,d) for a,b,c,d in product(range(4),repeat=4) if a<=b and a<=c and d<=c]
assert len(H)==85
print('true', [sum(b==t and b<c for a,b,c,d in H) for t in range(4)])
print('declared',sum(b==0 for a,b,c,d in H),'missed',sum(1<=b<=2 and b<c for a,b,c,d in H))
for e in [F(1,20),F(1,10),F(2,5)]:
    for alpha in [F(1,20),F(1,10),F(1,5)]:
        x=min(F(1),alpha/e)
        y=(alpha-e*x)/(1-e)
        assert 0<=y<=1 and x*e+y*(1-e)==alpha
        print(e,alpha,(1-e)*x+e*y)
```
