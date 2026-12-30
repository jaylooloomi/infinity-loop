```python
"""R11 ideal synthetic brightness. Complete 10-year windows allow orthogonal fits."""
from math import sin,cos,tau,sqrt
def compare(offsets):
    t=[year+offset for year in range(10) for offset in offsets]
    y=[2+cos(tau*.4*u+.3) for u in t]
    c=[cos(tau*1.4*u) for u in t]
    s=[sin(tau*1.4*u) for u in t]
    def dot(a,b):
        return sum(x*z for x,z in zip(a,b))/len(t)
    assert max(abs(sum(c)),abs(sum(s)),abs(dot(c,s)),abs(dot(c,c)-.5),abs(dot(s,s)-.5))<1e-10
    a,b=2*dot(c,y),2*dot(s,y)
    error=[v-sum(y)/len(y)-a*x-b*z for v,x,z in zip(y,c,s)]
    return max(map(abs,error)),sqrt(dot(error,error))
if __name__=='__main__':
    for offsets in [(0,),(.25,),(0,1/12),(0,.25),(0,.5)]:
        print(offsets,compare(offsets))
    assert compare((0,))[0]<1e-10
    assert compare((0,.5))[1]>.1
```
