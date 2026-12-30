```python
"""Paired synthetic trials. Uniform jitter, hidden dates and known amplitude."""
from math import tau,cos,sin,sqrt
from random import Random
from statistics import mean,stdev
F=(.4,1.4)
def energy(f,days,sigma):
    x=tau*f*days/365
    return 2*sigma**2+1-(sin(x)/x if x else 1)**2
def test(N=10000,days=14,sigma=.5,seed=1201):
    rng=Random(seed)
    expected=[energy(f,days,sigma) for f in F]
    cut=mean(expected)
    energy_sums=[0,0]
    wins=[0,0]
    paired=[]
    for _ in range(N):
        phi=rng.random()*tau
        records=[(rng.uniform(-days,days)/365,rng.uniform(-days,days)/365,
                  rng.gauss(0,sigma)-rng.gauss(0,sigma)) for j in range(10)]
        # Both candidate worlds share random inputs, never their labels at inference.
        decisions=[]
        for i,f in enumerate(F):
            score=sum((cos(tau*f*(j+a)+phi)-cos(tau*f*(j+b)+phi)+noise)**2
                      for j,(a,b,noise) in enumerate(records))/10
            energy_sums[i]+=score
            decisions.append(score>cut)
            wins[i]+=decisions[-1]==i
        paired.append((decisions[1]-decisions[0])/2)
    # Common offsets cancel, so under paired noise the two labels get
    # the same decision in every trial, hence exactly one correct.
    d=mean(paired)
    radius=1.96*stdev(paired)/sqrt(N)
    print(days,sigma,'expected',expected,'observed',[s/N for s in energy_sums],
          'wins',wins,'balanced',.5+d,'95% halfwidth',radius)
    return .5+d,radius
if __name__=='__main__':
    for days,sigma in [(14,.5),(14,.1),(30,.5),(0,.5)]:
        test(days=days,sigma=sigma)
```
