```python
"""R09 sharp opposite-type contamination threshold."""
from fractions import Fraction as F
from itertools import product

low=F(1,4)
e=F(1,5)
g=F(15,64)

def rates(s,d,a,b,alt):
    c=s-a*(s-d)
    u=d+b*(s-d) if alt else s-b*(s-d)
    return c,u

def score(c,u,eps):
    return (1-eps)*(c-low)-(u-low)

def margin(eps):
    return (1-eps)**2*g-(1-low)*eps

if __name__=='__main__':
    x=rates(1-e*g,low,0,e,False)
    y=rates(1,1-g,e,e,True)
    assert x==y and margin(e)==0
    print(x,y)
    for eps in (F(1,10),e,F(3,10)):
        null,alt=[],[]
        for s,d in product([F(i,64) for i in range(16,65)],repeat=2):
            if s-d<g:
                continue
            for a,b in product([0,eps/2,eps],repeat=2):
                null.append(score(*rates(s,d,a,b,False),eps))
                alt.append(score(*rates(s,d,a,b,True),eps))
        assert max(null)==0 and min(alt)==margin(eps)
        print(eps,len(null),max(null),min(alt))
    for i in range(1,51):
        eps=F(i,100)
        if eps<=F(1,3):
            gap=(1-low)*eps/(1-eps)**2
            A=(1-eps*gap,low,0,eps)
            B=(1,1-gap,eps,eps)
        else:
            gap=F(3,8)/(1-eps)
            A=(low+gap,low,0,eps)
            B=(1,1-gap,(1-low)/gap-1,eps)
        for S,D,a,b in (A,B):
            assert low<=D<S<=1 and S-D>=gap and 0<=a<=eps and 0<=b<=eps
        assert rates(*A,False)==rates(*B,True)
    print('50 threshold examples passed')
```
