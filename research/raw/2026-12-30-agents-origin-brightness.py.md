```python
"""Expected squared difference of two independently jittered visits."""
from cmath import exp
from math import tau
from itertools import combinations
def moments(u,f,b,n=8):
    h=14/365
    # Composite Simpson expectation on [-h,h]
    assert n%2==0
    z=zz=0j
    for k in range(n+1):
        t=u+h*(2*k/n-1)
        sample=exp(1j*tau*(f*t+.5*b*t*t))
        w=1 if k in (0,n) else (4 if k%2 else 2)
        z+=w*sample
        zz+=w*sample*sample
    z/=3*n
    return 1-abs(z)**2,zz/(3*n)-z*z

def scan(width,base=.4,steps=40,n=8):
    scores={g:[0.,0.] for g in combinations(range(10),5)}
    for i in range(steps+1):
        f=base+.02*(i/steps-.5)
        for k in range(steps+1):
            b=width*(2*k/steps-1)
            rows=[moments(j-4.5,f,b,n) for j in range(10)]
            ref=sum(a for a,z in rows)/10
            for g,v in scores.items():
                c=abs(sum(rows[j][1] for j in g))/5
                shift=abs(sum(rows[j][0] for j in g)/5-ref)
                v[0]=max(v[0],c)
                v[1]=max(v[1],c+shift)
    return [sorted((v[i],g) for g,v in scores.items()) for i in (0,1)]
if __name__=='__main__':
    for b in [.003,.01]:
        for f in [.4,1.4]:
            for ranked in scan(b,f):
                print(b,f,[(round(v,8),g) for v,g in ranked[:4]])
```
