```python
"""Minimum worst reads inside the same finite window with arbitrary ordering."""
from functools import lru_cache
from period import sequences


def random_access(p):
    rows=list(sequences(p))
    columns=[sum(1<<i for i,row in enumerate(rows) if row[t]=='1')
             for t in range(2*p-2)]

    @lru_cache(None)
    def possible(S,k):
        n=S.bit_count()
        if n<=1:
            return True
        if n>1<<k:
            return False
        for column in columns:
            a=column&S
            b=S^a
            if a and b and possible(a,k-1) and possible(b,k-1):
                return True
        return False

    answer=next(k for k in range(p+1,2*p-1) if possible((1<<len(rows))-1,k))
    possible.cache_clear()
    return answer


if __name__=='__main__':
    for p in range(3,10):
        print(p,random_access(p))
```
