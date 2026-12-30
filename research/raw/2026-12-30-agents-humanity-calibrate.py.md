```python
"""R07 anonymous votes. Exact integer binomial tail sums."""
from math import comb, exp
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def masses(n,x):
    a,b=x.numerator,x.denominator-x.numerator
    return [comb(n,k)*a**k*b**(n-k) for k in range(n+1)]

def risk(m,n,s,d,gap):
    control=masses(m,s)
    def select(rate):
        cumulative=[0]
        for count in masses(n,rate):
            cumulative.append(cumulative[-1]+count)
        acc=0
        for i,count in enumerate(control):
            limit=(2*i*n*gap.denominator-m*n*gap.numerator)//(2*m*gap.denominator)
            acc+=count*cumulative[max(0,limit+1)]
        return F(acc,s.denominator**m*rate.denominator**n)
    return float(select(s)), float(1-select(d)), exp(-float(gap)**2/(2*(1/m+1/n)))

if __name__=='__main__':
    p=q=F(1,5)
    r=p+q-2*p*q
    s=1-3*q*(1-q)
    d=1-3*r*(1-r)
    print(s,d,s-d)
    for m,n in [(20,380),(50,350),(100,300),(200,200),(400,400),(401,401),(25,1000)]:
        print(m,n,*risk(m,n,s,d,s-d))
    for total in (40,400):
        def worst(m):
            return max(risk(m,total-m,s,d,s-d)[:2])
        print(total,min((worst(m),m) for m in range(1,total)),worst(total//2))
```
