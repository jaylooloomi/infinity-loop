```python
"""Frozen threshold under misspecification. Independent trial labels and noise."""
from scatter import energy,F
from random import Random
from math import cos,tau,sqrt
from statistics import mean
threshold=mean(energy(f,14,.5) for f in F)
def accuracy(width,sigma,shared=False,N=20000):
    rng=Random(1213)
    score=0
    for _ in range(N):
        i=rng.randrange(2)
        w=tau*F[i]
        phase=tau*rng.random()
        total=0
        for j in range(10):
            a,b=[rng.uniform(-width,width)/365 for z in range(2)]
            if shared:b=a
            delta=cos(w*(j+a)+phase)-cos(w*(j+b)+phase)
            total+=(delta+rng.gauss(0,sqrt(2)*sigma))**2
        score+=int(total>10*threshold)==i
    return score/N
if __name__=='__main__':
    for w,s,b in [(14,.5,False),(14,.5,True),(7,.5,False),(30,.5,False),(14,.1,False),(14,.8,False)]:
        print(w,s,b,accuracy(w,s,b))
```
