```python
from functools import lru_cache
from period import sequences


def depth(p):
    rows=tuple(x[:2*p-2] for x in sequences(p))

    @lru_cache(None)
    def best(words):
        if len(words)==1:
            return 0
        if len(set(words))<len(words):
            return 2*p+1
        zero=tuple(w[1:] for w in words if w[0]=='0')
        one=tuple(w[1:] for w in words if w[0]=='1')
        skip=best(tuple(sorted(zero+one)))
        if not zero or not one:
            return skip
        return min(skip,1+max(best(zero),best(one)))

    ans=best(tuple(sorted(rows)))
    print(p,ans,2*p-2-ans,best.cache_info(),flush=True)
    best.cache_clear()


if __name__=='__main__':
    for p in range(3,13):
        depth(p)
```
