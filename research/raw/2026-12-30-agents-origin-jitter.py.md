```python
"""Fixed visit budget. All 'days' use an ideal 365-day year."""
from math import cos,sin,tau,sqrt
from random import Random
from statistics import mean,stdev

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def basis(t,f):
    out=[]
    for fun in [lambda x:1,cos,sin]:
        v=[fun(tau*f*x) for x in t]
        for u in out:
            s=dot(u,v)
            v=[x-s*y for x,y in zip(v,u)]
        norm=sqrt(dot(v,v))
        assert norm>1e-8
        out.append([x/norm for x in v])
    return out

def choose(y,t):
    # Squared projection is total sum of squares minus residual sum of squares.
    a,b=[sum(dot(y,u)**2 for u in basis(t,f)) for f in (.4,1.4)]
    return .5 if abs(a-b)<1e-8 else int(b>a)

def simulate(N=2000,seed=1104):
    rng=Random(seed)
    scores={}
    for _ in range(N):
        label=rng.randrange(2)
        f=.4+label
        phi=rng.random()*tau
        noise=[rng.gauss(0,.5) for i in range(20)]
        shifts=[rng.uniform(-1,1) for i in range(20)]
        for delay,jitter,rounded in [(0,0,0),(0,14,0),(0,14,1),(30,0,0),(30,14,0),(182.5,0,0),(182.5,14,0)]:
            nominal=[i//2+(i%2)*delay/365 for i in range(20)]
            actual=[x+jitter*s/365 for x,s in zip(nominal,shifts)]
            y=[2+cos(tau*f*x+phi)+e for x,e in zip(actual,noise)]
            guess=choose(y,nominal if rounded else actual)
            scores.setdefault((delay,jitter,rounded),[]).append(1-abs(guess-label))
    for k,v in scores.items():
        print(k,sum(v),mean(v),round(stdev(v)/sqrt(N),5),v.count(.5))
    assert set(scores[0,0,0])==set(scores[0,14,1])=={.5}
    return scores
if __name__=='__main__':
    simulate()
```
