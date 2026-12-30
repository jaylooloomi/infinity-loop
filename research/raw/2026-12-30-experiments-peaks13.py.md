```python
"""Check R13 directly in time rather than polar coordinates."""
from math import sin,radians,tau,sqrt
def peak(h):
    def force(x,v):return -.2*v-9.81*sin(x)
    x,v=radians(5),0
    peaks=[]
    for i in range(int(82/h)):
        u=v
        a=force(x,v)
        b=force(x+h*v/2,v+h*a/2)
        c=force(x+h*(v+h*a/2)/2,v+h*b/2)
        d=force(x+h*(v+h*b/2),v+h*c)
        x+=h*(6*v+h*(a+b+c))/6
        v+=h*(a+2*b+2*c+d)/6
        if u>0>=v:
            peaks.append((i+u/(u-v))*h)
    assert len(peaks)==40
    return peaks[-1]-40*tau/sqrt(9.8)
for h in (.002,.001,.0005):
    t=peak(h)
    print(h,t*1000)
    assert abs(t-.002395707)<2e-7
# Upper bound by integrating the damped cos^4 envelope at the initial phase.
from math import atan,exp,cos
d=sqrt(9.8)
c=9.81**2*radians(5)**2/(6*d**3)
a=2*(.1-c)/d
phi=-atan(.1/d)
def integral(k):
    return (a*cos(k*phi)-k*sin(k*phi))/(a*a+k*k)
I=(3/a+4*integral(2)+integral(4))/8
total=c*I/(d*(d-c)*(1-exp(-a*tau)))
assert total<.01
print('sum of envelope bounds, ms',total*1000)
```
