```python
"""R06 exact distribution of named bit and anonymous count."""
from itertools import product
from fractions import Fraction as F
from collections import Counter

groups=((0,0,0),(0,0,1),(0,1,1),(0,1,2))
def joint(route,p,q,r=F(1,2)):
    out=Counter()
    for truth,*bits in product(range(2),repeat=7):
        a,b=sum(bits[:3]),sum(bits[3:])
        w=(r if truth else 1-r)*p**a*(1-p)**(3-a)*q**b*(1-q)**(3-b)
        x,y,z=[truth ^ bits[src] ^ bits[3+i] for i,src in enumerate(route)]
        out[x,y+z]+=w
    assert sum(out.values())==1
    return out

def pair(out):
    A=sum(w for (_,k),w in out.items() if k!=1)
    B=sum(w*F(k if x else 2-k,2) for (x,k),w in out.items())
    return A,B

if __name__=='__main__':
    for p,q,r in product([F(1,10),F(1,5),F(1,2)],[F(1,5),F(1,4)],[0,F(1,2),1]):
        s=1-2*q*(1-q)
        d=s-2*p*(1-p)*(1-2*q)**2
        observed=[pair(joint(g,p,q,r)) for g in groups]
        assert observed==[(s,s),(d,(s+d)/2),(s,d),(d,d)]
    for g in groups:
        print(g,*map(float,pair(joint(g,F(1,5),F(1,5)))))
    assert joint(groups[0],F(1,5),F(1,5))==joint(groups[3],F(1,8),F(1,10))
    print("72 check cases and entire distribution collision passed")
```
