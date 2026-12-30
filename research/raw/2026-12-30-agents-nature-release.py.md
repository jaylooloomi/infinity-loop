```python
"""Pick a release clock phase with symmetric bounded jitter.
Numerical delay from damped.py. Units milliseconds.
"""
from damped import simulate,refined
from math import tau,sqrt,floor
T=1000*tau/sqrt(9.81-.1**2)
q=10
jitter=1
D=[1000*x for x in simulate(5,.1,256)[1]]
def margin(i):
    return (D[i-1]/2-jitter)/(i*T+D[i-1]/2)
def phase(i,rho=0):
    return (-(i*T+D[i-1]/2-rho*D[i-1]/2))%q
def ticks(i,rho):
    z=phase(i,rho)
    def limits(t):
        return (floor((z-jitter+t*(1-rho))/q),floor((z+jitter+t*(1+rho))/q))
    return limits(i*T),limits(i*T+D[i-1])
if __name__=='__main__':
    best=max(range(1,len(D)+1),key=margin)
    upper=(1000*refined(5,.1)[0]/2-jitter)/((len(D)+1)*T)
    print('best',best,margin(best)*1e6,'ppm','tail cap',upper*1e6)
    assert upper<margin(best)
    for i in range(1,13):
        print(i,D[i-1],phase(i),margin(i)*1e6,ticks(i,0),ticks(i,8e-6))

if __name__=="__main__":
    from itertools import combinations
    from math import cos
    def score(y):
        distances=[b-a for a,b in combinations(y,2)]
        return max(sqrt(max(0,5+2*sum(cos(2*tau*f*d) for d in distances)))/5
                   for f in (.39+i/20000 for i in range(401)))
    ranked=sorted((score(y),y) for y in combinations(range(10),5))
    print('window',ranked[:9])
```
