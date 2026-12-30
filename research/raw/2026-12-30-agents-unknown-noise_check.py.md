```python
"""Independent model-based variance using fourth trigonometric moments."""
from math import tau,sin,sqrt
from statistics import mean


def variance(f,s,k):
    x=tau*f*14/365
    u,v=sin(x)/x,sin(2*x)/(2*x)
    m=1-u*u
    m4=.75*(3-4*u*u+v*v)
    c=-(v-u*u)**2/18
    var=m4-m*m+8*s*s*m+8*s**4
    return (var-c)/(10-k)+c+8*s**4/k


for s in (.1,.5):
    vals={k:sqrt(mean(variance(f,s,k) for f in (.4,1.4))) for k in range(1,10)}
    print(s,min(vals,key=vals.get),min(vals.values()))
```
