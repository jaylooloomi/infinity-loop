```python
"""R13 variance and independent Monte Carlo check. One label per trial."""
from scatter import F,energy
from math import sin,cos,sqrt,tau
from statistics import mean
from random import Random

def variance(f,sigma,k):
    m=10-k
    x=tau*f*14/365
    s=sin(x)/x
    r=sin(2*x)/(2*x)
    u=1-s*s
    v=(r-s*s)**2/2
    fourth=1.5*(1.5-2*s*s+.5*r*r)
    V=fourth-u*u+8*sigma**2*u+8*sigma**4
    return V/m-v*(m-1)/(9*m)+8*sigma**4/k

def check(sigma,n=20000):
    mu=[energy(f,14,0) for f in F]
    cut=mean(mu)
    grids={k:[0,0,0] for k in range(1,10)}
    paired=[]
    for seed in (31013,31017):
        rng=Random(seed)
        for _ in range(n//2):
            label=rng.randrange(2)
            w=tau*F[label]
            phase=rng.uniform(0,tau)
            total=[]
            for j in rng.sample(range(10),10):
                x,y=[cos(w*(j+rng.uniform(-14,14)/365)+phase) for _ in range(2)]
                noise=rng.gauss(0,sigma)-rng.gauss(0,sigma)
                total.append(((x-y+noise)**2,noise**2))
            shift=sum(a for a,b in total)
            control=0
            correct={}
            for k,(a,b) in enumerate(total[:-1],1):
                shift-=a
                control+=b
                z=shift/(10-k)-control/k
                e=z-mu[label]
                correct[k]=int((z>cut)==label)
                g=grids[k]
                g[0]+=e
                g[1]+=e*e
                g[2]+=correct[k]
            paired.append(correct[3]-correct[5])
    for k,(e,q,c) in grids.items():
        sd=sqrt(mean(variance(f,sigma,k) for f in F))
        empirical=sqrt(q/n-(e/n)**2)
        print(sigma,k,round(sd,6),round(empirical,6),c/n)
        assert abs(empirical/sd-1)<.05
    print('3 minus 5',mean(paired),1.96*sqrt((mean(x*x for x in paired)-mean(paired)**2)/(n-1)))
if __name__=='__main__':
    for sigma in (.1,.5):check(sigma)
```
