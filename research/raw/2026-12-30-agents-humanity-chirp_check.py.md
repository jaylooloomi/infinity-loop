```python
"""Pairwise cosine check on Origin's grid."""
from itertools import combinations
from math import cos,pi,sqrt
def sweep(width):
    years=range(10)
    pairs=list(combinations(years,2))
    scores={j:0 for j in combinations(years,5)}
    ids={j:[pairs.index(p) for p in combinations(j,2)] for j in scores}
    for h in range(-20,21):
        for k in range(-20,21):
            f=.4+h/2000
            b=k*width/20
            vals=[cos(4*pi*(x-y)*(f+b*(x+y-9)/2)) for x,y in pairs]
            for j,idx in ids.items():
                scores[j]=max(scores[j],5+2*sum(vals[i] for i in idx))
    return sorted((sqrt(v)/5,j) for j,v in scores.items())
if __name__=='__main__':
    for w in [.003,.01]:
        print(w,sweep(w)[:5])
```
