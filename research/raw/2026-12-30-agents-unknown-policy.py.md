```python
"""Build and independently replay adaptive binary period queries."""
from math import lcm
from functools import lru_cache
from period import sequences


def build(p):
    words=list(sequences(p).values())
    d=lcm(*range(1,p+1))
    count=min(6*p,d)
    columns=[int(''.join(w[t%len(w)] for w in reversed(words)),2)
             for t in range(count)]

    @lru_cache(None)
    def tree(S,k):
        n=S.bit_count()
        if n==1:
            return S.bit_length()-1
        if n>1<<k:
            return None
        choices=[]
        for t,col in enumerate(columns):
            b=S&col
            worst=max(b.bit_count(),n-b.bit_count())
            if worst<n and worst<=1<<(k-1):
                choices.append((worst,t,b))
        for _,t,b in sorted(choices):
            left=tree(S^b,k-1)
            if left is not None:
                right=tree(b,k-1)
                if right is not None:
                    return t,left,right
        return None

    assert 2**p<len(words)<=2**(p+1)
    policy=tree((1<<len(words))-1,p+1)
    assert policy is not None
    depths=[]
    last=0
    for i,w in enumerate(words):
        node=policy
        depth=0
        while isinstance(node,tuple):
            t,zero,one=node
            last=max(t,last)
            node=w[t%len(w)]
            node=zero if node=='0' else one
            depth+=1
        assert node==i
        depths.append(depth)
    assert max(depths)==p+1
    print(p,d,len(words),max(depths),last,flush=True)
    tree.cache_clear()
    return policy


if __name__=='__main__':
    for p in range(3,14):
        build(p)
```
