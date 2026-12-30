```python
"""Independent micro-slot calendar and pendulum series checks."""
from itertools import product
from math import sin,pi,comb,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'agents'/'unknown'))
from repair import claims,choices
# Four slots/day; anchor days 0,1 plus at most three steps on either side.
valid=set()
for a,b,c,d in product(range(-12,20),repeat=4):
    mask=((a//4==0)+2*(d//4==1)+4*(a//4<b//4)+8*(b//4<c//4)
          +16*(c//4<d//4)+32*(0<=b//4<=1)+64*(c<a))
    valid.add(mask)
for omit in range(128):
    ids=tuple(name for i,name in enumerate(claims) if omit>>i&1)
    assert (ids in choices)==any(m|omit==127 for m in valid)
print('128 deletion subsets matched')
def ratio(angle):
    q=sin(pi*angle/360)**2/16
    return sum(comb(2*i,i)**2*q**i for i in range(12))
target=sqrt(1.001/.999)
assert ratio(7.2458976)<target<ratio(7.2458977)
print('linear equivalent at five degrees',ratio(5)**2)
```
