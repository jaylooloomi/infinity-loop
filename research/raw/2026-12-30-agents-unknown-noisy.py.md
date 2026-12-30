```python
"""Exact 2-action query LP by intersections of all boundary lines."""
from fractions import Fraction as F
from itertools import combinations,product


def best(q,e,alpha,randomized=True):
    # With truth z, the chance we accept the cheap action is
    # p(z,0)*x + p(z,1)*y for acceptance rates x,y.
    probabilities=[(1-e,e) if z==0 else (e,1-e) for z in q]
    bounds=[(F(-1),0,0),(F(1),0,1),(0,F(-1),0),(0,F(1),1)]
    bounds.extend((a,b,alpha) for a,b in probabilities[1:])
    pts=set()
    for (a,b,c),(d,f,g) in combinations(bounds,2):
        det=a*f-d*b
        if det:
            x,y=(c*f-g*b)/det,(a*g-d*c)/det
            if all(k*x+l*y<=m for k,l,m in bounds):
                if randomized or all(v in (0,1) for v in (x,y)):
                    pts.add((x,y))
    return max(probabilities[0][0]*x+probabilities[0][1]*y for x,y in pts)


def analytic(e,a):
    if e==0:
        return F(1)
    if a<=e:
        return (1-e)*a/e
    return 1-e+e*(a-e)/(1-e)


if __name__=='__main__':
    n=0
    for i,j in product(range(11),range(21)):
        e,a=F(i,20),F(j,20)
        for tail in product(range(2),repeat=3):
            q=(0,)+tail
            ans=best(q,e,a)
            assert ans==(analytic(e,a) if all(tail) else a)
            n+=1
    print(n,'checks passed')
    for j in (1,2,4):
        a=F(j,20)
        print(a,*[best((0,1,1,1),F(1,10),a,r) for r in (False,True)])
```
