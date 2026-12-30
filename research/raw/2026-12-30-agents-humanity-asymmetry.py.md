```python
"""Exact audit for H4a. A channel records P(vote 1 | source x) for x=0,1."""
from fractions import Fraction as F
from itertools import product

def prob(bit, rate):
    return rate if bit else 1-rate

def risk(channels, truth, split, p=F(1,5)):
    total=0
    for s,t,*votes in product(range(2),repeat=5):
        if (sum(votes)>=2)==truth:
            continue
        w=prob(s^truth,p)*prob(t^truth,p)
        for c,v,x in zip(channels,votes,(s,s,t if split else s)):
            w*=prob(v,c[x])
        total+=w
    return total

def delta(channels, truth, p=F(1,5)):
    a,b,c=channels
    d=[x+y-2*x*y for x,y in zip(a,b)]
    return (1-2*truth)*p*(1-p)*(d[0]-d[1])*(c[1]-c[0])

if __name__=='__main__':
    q=F(1,5)
    channels=((q,1-q),(F(3,10),1-q),(q,1-q))
    for t in [0,1]:
        print(t,*[float(risk(channels,t,j)) for j in (False,True)],float(delta(channels,t)))
    count=0
    for flat in product([0,F(1,2),1],repeat=6):
        for t,p in product([0,1],[q,F(1,2)]):
            channels=flat[:2],flat[2:4],flat[4:]
            assert risk(channels,t,True,p)-risk(channels,t,False,p)==delta(channels,t,p)
            count+=1
    print(count,"passed")
```
