```python
"""Ideal pendulum. Times in seconds, lengths in metres, angles in degrees.
Before calculating: test AGM against Simpson <= 1e-11 s;
predict 10 degree delay detectable within 4 cycles at 10 ms,
but 1 degree requires >100 if unknown start phase."""
from math import sqrt, pi, radians, cos, sin, floor, ceil

T0=2*pi/sqrt(9.81)
def period(theta):
    a,b=1.,cos(radians(theta)/2)
    for _ in range(8):
        a,b=(a+b)/2,sqrt(a*b)
    return T0/a

def integral(theta,N=4096):
    k=sin(radians(theta)/2)
    du=pi/(2*N)
    def f(i):
        return 1/sqrt(1-(k*sin(du*i))**2)
    return 4/sqrt(9.81)*du/3*(f(0)+f(N)+sum((4 if i%2 else 2)*f(i) for i in range(1,N)))

def outcomes(T,n,q):
    return {floor(n*T/q),ceil(n*T/q)}

def first(T,q):
    n=1
    while outcomes(T,n,q)&outcomes(T0,n,q):
        n+=1
    return n

if __name__=='__main__':
    print('T0',T0)
    for angle in [1,5,10,20,45]:
        T=period(angle)
        assert abs(integral(angle)-T)<1e-11
        q=.01
        n=first(T,q)
        print(angle,T,1000*(T-T0),n,ceil(2*q/(T-T0)),outcomes(T0,n,q),outcomes(T,n,q))
        if angle==10: print("prediction n<=4",n<=4)
        if angle==1: assert n>100
```
