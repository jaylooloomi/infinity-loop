```python
"""A witness interval counts as one claim; time inside a day is continuous."""
from itertools import combinations, product

# tuples are (event, earliest, latest) or (earlier, later, day increment).
def feasible(claims):
    edges=[s for s in claims if isinstance(s[1],str)]
    anchors=[s for s in claims if not isinstance(s[1],str)]
    day={v:-4 for v in 'ABCD'}
    for v,lo,hi in anchors:
        day[v]=max(day[v],lo)
    left=set(day)
    while left:
        ready={v for v in left if not any(x in left and v==y for x,y,_ in edges)}
        if not ready:
            return False
        for x,y,w in edges:
            if x in ready:
                day[y]=max(day[y],day[x]+w)
        left-=ready
    return all(day[v]<=hi for v,lo,hi in anchors)


def solve(claims):
    minimal=[]
    keys=tuple(claims)
    for k in range(len(keys)+1):
        for ids in combinations(keys,k):
            if not feasible([claims[i] for i in ids]) and not any(set(s)<=set(ids) for s in minimal):
                minimal.append(ids)
    return minimal


def count(x,y):
    # Independent enumeration: A<D fixed to days 0 and 1.
    return sum(a<b<c<d and (not x or a//4<b//4) and b//4<c//4
               and (not y or c//4<d//4)
               for a,b,c,d in product(range(4),range(8),range(8),range(4,8)))


if __name__=='__main__':
    for x,y in product((0,1),repeat=2):
        case={'a':('A',0,0),'d':('D',1,1),'ab':('A','B',x),
              'bc':('B','C',1),'cd':('C','D',y)}
        mus=solve(case)
        assert bool(count(x,y))== (not mus)
        print(x,y,count(x,y),mus)
        extra={**case,'b':('B',0,1),'ca':('C','A',0)}
        print('extended',solve(extra))
```
