```python
"""Adaptive single-bit query feasibility for d=lcm(1,...,p)."""
from functools import lru_cache
from math import lcm
from period import sequences


def feasible(p,k):
    words=list(sequences(p).values())
    d=lcm(*range(1,p+1))
    columns=[sum(1<<i for i,w in enumerate(words) if w[j%len(w)]=='1') for j in range(d)]
    @lru_cache(None)
    def test(S,k):
        n=S.bit_count()
        if n>1<<k:
            return False
        if n<=k+1:
            return True
        split=set()
        for col in columns:
            A=S&col
            B=S^A
            a=A.bit_count()
            if not 0<a<n or max(a,n-a)>1<<(k-1):
                continue
            if a<n-a or (a==n-a and A<B):
                A,B=B,A
            split.add((A,B))
        return any(test(A,k-1) and test(B,k-1)
                   for A,B in sorted(split,key=lambda pair:pair[0].bit_count()))
    # First query by translation symmetry; complementary outcomes are isomorphic.
    result=test(columns[0],k-1)
    print(p,d,len(words),k,result,test.cache_info(),flush=True)
    return result


if __name__=='__main__':
    for p in range(3,11):
        for k in range(p+1,2*p-1):
            if feasible(p,k):
                break
```
