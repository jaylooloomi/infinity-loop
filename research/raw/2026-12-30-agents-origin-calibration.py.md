```python
"""Synthetic paired observations, same total budget with varying controls."""
from scatter import F,energy
from math import tau,cos,sqrt
from statistics import mean,stdev
from random import Random
def trial(sigma,n=5000):
    rng=Random(1301)
    mu=[energy(f,14,0) for f in F]
    threshold=mean(mu)
    stats={k:[] for k in range(1,10)}
    for _ in range(n):
        phase=rng.random()*tau
        rows=[(j,rng.uniform(-14,14)/365,rng.uniform(-14,14)/365,
               rng.gauss(0,sqrt(2)*sigma)) for j in range(10)]
        rng.shuffle(rows)
        for i,f in enumerate(F):
            z=[(cos(phase+tau*f*(j+a))-cos(phase+tau*f*(j+b))+e)**2 for j,a,b,e in rows]
            for k in stats:
                score=sum(z[k:])/(10-k)-sum(r[3]**2 for r in rows[:k])/k
                stats[k].append((score-mu[i],int((score>threshold)==i)))
    for k,v in stats.items():
        errors,correct=zip(*v)
        print(sigma,k,round(mean(errors),5),round(stdev(errors),5),mean(correct))
if __name__=='__main__':
    for sigma in (.1,.5):
        trial(sigma)
```
