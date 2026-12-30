```python
"""Damped pendulum. Compare at successive positive turning points.
Check 128 vs 256 RK4 steps per cycle, target < 1 microsecond.
"""
from math import sin,cos,sqrt,atan,radians,tau
def simulate(deg,gamma,steps=128,n=40):
    w2=9.81
    d=sqrt(w2-gamma**2)
    phase0=-atan(gamma/d)
    h=tau/steps
    r=radians(deg)*sqrt(w2)/d
    c=w2*r*r/(6*d)
    assert c<gamma and c<d
    bound=c/(2*(gamma-c)*d)
    def rhs(phi,r):
        x=r*cos(phi)
        u=w2/d*(x-sin(x))/r
        a=d-u*cos(phi)
        return (-gamma*r-r*u*sin(phi))/a, u*cos(phi)/(a*d)
    delay=0.
    trace=[]
    for j in range(steps*n):
        p=phase0+j*h
        a,b=rhs(p,r)
        e,f=rhs(p+h/2,r+h*a/2)
        i,k=rhs(p+h/2,r+h*e/2)
        l,m=rhs(p+h,r+h*i)
        r+=h*(a+2*e+2*i+l)/6
        delay+=h*(b+2*f+2*k+m)/6
        if (j+1)%steps==0:
            trace.append(delay)
    assert 0<trace[-1]<bound
    return bound,trace

if __name__=='__main__':
    for deg,gamma in [(1,.1),(5,.1),(10,.1),(5,.05)]:
        b,t=simulate(deg,gamma)
        _,v=simulate(deg,gamma,256)
        err=max(abs(x-y) for x,y in zip(t,v))
        assert err<1e-6
        print(deg,gamma,'bound ms',b*1000,'delays ms',[v[i-1]*1000 for i in (1,5,10,20,40)],'diff s',err)

def refined(deg,gamma):
    from math import exp
    d=sqrt(9.81-gamma**2)
    c=9.81*(radians(deg)*sqrt(9.81)/d)**2/(6*d)
    a=2*(gamma-c)/d
    assert a>0 and d>c
    B=c/(d*(d-c))*(3/(8*a)+1/4+1/32)
    return B,B/(1-exp(-a*tau))
if __name__=='__main__':
    print('tail bound, sum ms', [1000*x for x in refined(5,.1)])
```
