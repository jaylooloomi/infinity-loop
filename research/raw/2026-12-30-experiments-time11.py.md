```python
"""Independent checks via period series, integer dates and analytic window."""
from math import pi,sin,sqrt,comb,floor,ceil
from fractions import Fraction
from itertools import product
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'agents'/'origin'))
from seasons import compare
for i in range(101):
    delta=i/100
    assert abs(compare((0,delta))[1]-abs(sin(pi*delta))/sqrt(2))<1e-11
T=2*pi/sqrt(9.81)
for angle in (5,10):
    m=sin(pi*angle/360)**2
    actual=T*sum(comb(2*j,j)**2*(m/16)**j for j in range(12))
    def readings(x):return {floor(x*100),ceil(x*100)}
    print(angle,actual,[n for n in range(1,16) if readings(n*T).isdisjoint(readings(n*actual))])
H=[h for h in product(range(4),repeat=4) if h[0]<min(h[1:3]) and h[3]<h[2]]
sizes=Counter(h[2] for h in H)
weights={h:Fraction(1,len(sizes)*sizes[h[2]]) for h in H}
for j in (1,3):
    accuracy=risk=0
    for t in set(h[j] for h in H):
        group=[h for h in H if h[j]==t]
        risk=max(risk,max(weights[h] for h in group)/sum(weights[h] for h in group))
        accuracy+=max(sum(weights[h] for h in group if (h[1]<h[2])==x) for x in (0,1))
    print(j,accuracy,risk)
```
