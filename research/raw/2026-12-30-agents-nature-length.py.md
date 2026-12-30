```python
"""Overlap of possible periods given an unknown but constant effective length."""
from pendulum import T0,period,integral
from math import sqrt,ceil
lo,hi=.999,1.001
def gap(angle,F):
    return sqrt(lo)*F(angle)-sqrt(hi)*T0

def boundary(F):
    a,b=0,15
    for _ in range(45):
        x=(a+b)/2
        if gap(x,F)<=0:
            a=x
        else:
            b=x
    return (a+b)/2

if __name__=='__main__':
    print(boundary(period),boundary(integral))
    assert abs(boundary(period)-boundary(integral))<1e-9
    for ang in [1,5,7,7.25,10]:
        print(ang,gap(ang,period)*1000,(period(ang)/T0)**2)
    for a,b in [(1,5),(5,10)]:
        diff=sqrt(lo)*(period(b)-period(a))
        print(a,b,1000*diff,ceil(.03/diff))

def possible(a,b,n):
    # Each observed tick number z requires z-1 < n*T/q < z+1.
    from math import floor
    x,y=n*period(a)/.01,n*period(b)/.01
    pairs=set()
    for i in range(floor(x*sqrt(lo)),ceil(x*sqrt(hi))+1):
        for j in range(floor(y*sqrt(lo)),ceil(y*sqrt(hi))+1):
            if max(sqrt(lo),(i-1)/x,(j-1)/y)<min(sqrt(hi),(i+1)/x,(j+1)/y):
                pairs.add((i,j))
    return pairs

if __name__=='__main__':
    for a,b in [(1,5),(5,10)]:
        bound=ceil(.03/(sqrt(lo)*(period(b)-period(a))))
        print(a,b,[(n,len(possible(a,b,n)&possible(0,0,n))) for n in range(1,bound+1)])
```
