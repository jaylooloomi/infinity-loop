```python
"""Check the necessary conditions on single missing noncentral observations."""
from omit import omissions,curve
def mag(g):
    a,b,c,d=g
    return abs(a-b+c-d)
for n in range(6,61,2):
    for t,(a,b) in omissions(n).items():
        if 2*t==n:continue
        if curve(a)[t]<curve(b)[t]:a,b=b,a
        assert curve(a)[t]-curve(b)[t]==4
        assert (mag(a),mag(b))==(4,0)
        assert b.count(t)>=2
        print(n,t,a,b)
```
