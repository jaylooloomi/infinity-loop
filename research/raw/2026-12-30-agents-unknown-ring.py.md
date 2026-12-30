```python
"""Independent ring check via products over circular windows."""
from itertools import combinations
from collections import Counter
from math import prod
from fractions import Fraction


def code(marks):
    signs=[-1 if i in marks else 1 for i in range(12)]*2
    path=[]
    for n in range(1,13):
        total=sum(prod(signs[i:i+n])>0 for i in range(12))
        path.append((total,prod(signs[1:n+1])))
    return tuple(path)


def orbit(marks):
    return min(tuple(sorted((d*i+b)%12 for i in marks))
               for d in (-1,1) for b in range(12))


def cost(paths):
    counts=Counter(paths)
    length={x:next(n for n in range(1,13) if
                   sum(x[:n]==y[:n] for y in counts)==1) for x in counts}
    return (Fraction(sum(length.values()),len(counts)),
            Fraction(sum(length[x] for x in paths),len(paths)),max(length.values()))


for k in (4,6):
    marks=list(combinations(range(12),k))
    paths=list(map(code,marks))
    curves=[tuple(x for x,s in seq) for seq in paths]
    classes={orbit(m):c for m,c in zip(marks,curves)}
    print(k,len(classes),len(set(curves)),cost(curves))
    for c,v in Counter(classes.values()).items():
        if v>1:
            print(c,[m for m in classes if classes[m]==c])
    if k==4:
        print(cost(paths),cost([tuple(s for x,s in seq) for seq in paths]))
```
