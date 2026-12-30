```python
from pendulum import T0,period,outcomes
from math import floor
from fractions import Fraction as F
from collections import Counter

def histories(T,n,q=.01):
    P=T/q
    cuts=sorted({(-i*P)%1 for i in range(n+1)}|{1.})
    return {tuple(floor(i*P+(a+b)/2) for i in range(1,n+1)) for a,b in zip(cuts,cuts[1:])}

for angle in (5,10):
    T=period(angle)
    first=next(i for i in range(1,20) if histories(T0,i).isdisjoint(histories(T,i)))
    print(angle,first)
    for i in ([13,14] if angle==5 else [4,5,6]):
        print(i,outcomes(T0,i,.01),outcomes(T,i,.01))
        x,y=i*T0/.01,i*T/.01
        if floor(x)+1==floor(y):
            print('equal prior uniform phase error',min(x-floor(x),1-y+floor(y))/2)

dates=[(a,b,c,d) for c in [1,2,3] for d in range(c) for a in range(c) for b in range(a+1,4)]
freq=Counter(c for a,b,c,d in dates)
p={r:F(1,3*freq[r[2]]) for r in dates}
for idx in [1,3]:
    correct=0
    peak=0
    for day in {r[idx] for r in dates}:
        rows=[r for r in dates if r[idx]==day]
        correct+=max(sum(p[r] for r in rows if (r[1]<r[2])==truth) for truth in [True,False])
        peak=max(peak,max(p[r] for r in rows)/sum(p[r] for r in rows))
    print(idx,correct,peak)
```
