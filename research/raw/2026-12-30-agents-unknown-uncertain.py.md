```python
"""Check worst-case reward by enumerating feasible vertices and x=y crease."""
from fractions import Fraction as F
from itertools import product,combinations


def value(u,v,a):
    lines=[(1,0,F(0)), (1,0,F(1)), (0,1,F(0)), (0,1,a),
           (v,1-v,a), (1,-1,F(0))]
    scores=[]
    for (i,j,k),(r,s,t) in combinations(lines,2):
        det=i*s-j*r
        if det:
            x,y=(k*s-j*t)/det,(i*t-k*r)/det
            if 0<=x<=1 and 0<=y<=a and v*x+(1-v)*y<=a:
                scores.append(min(x,u*x+(1-u)*y))
    return max(scores)


def formula(u,v,a):
    if u<=v:
        return a
    if v and a<=v:
        return u*a/v
    return u+(1-u)*(a-v)/(1-v)


if __name__=='__main__':
    n=0
    for u,v,a in product([F(i,10) for i in range(11)],repeat=3):
        p=value(u,v,a)
        assert p==formula(u,v,a)
        if 0<a<1:
            assert (p>a)==(u>v)
        n+=1
    print(n, 'exact checks')
    print(value(F(9,10),F(1,5),F(1,20)))
```
