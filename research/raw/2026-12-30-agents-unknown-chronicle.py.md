```python
"""Four fictional events. Check anchored DAG criterion by direct calendar search."""
from itertools import product, permutations
from collections import Counter


def closure(n,edges):
    paths=[[None]*n for i in range(n)]
    for i in range(n):
        paths[i][i]=0
    for i,j in edges:
        paths[i][j]=1
    for k,i,j in product(range(n),repeat=3):
        if paths[i][k] is not None and paths[k][j] is not None:
            paths[i][j]=max(paths[i][j] or 0, paths[i][k]+paths[k][j])
    return paths


def brute(n,a,b):
    unknown=sorted(set(range(n))-{a,b})
    masks=set()
    for days in product(range(-n,2+n),repeat=n-2):
        times={a:0,b:1,**dict(zip(unknown,days))}
        masks.add(frozenset((i,j) for i,j in permutations(range(n),2)
                            if times[i]<times[j]))
    return masks


def run(n):
    pairs=list(permutations(range(n),2))
    calendars={(a,b):brute(n,a,b) for a,b in pairs}
    stats=Counter()
    for bits in product((0,1),repeat=len(pairs)):
        edges={e for e,v in zip(pairs,bits) if v}
        paths=closure(n,edges)
        if any(paths[i][i]>0 for i in range(n)):
            stats['cyclic']+=1
            continue
        stats['DAG']+=1
        for a,b in pairs:
            if paths[b][a] is not None:
                kind='reverse'
            elif (paths[a][b] or 0)>1:
                kind='too long'
            else:
                kind='feasible'
            assert (kind=='feasible')==any(edges<=cal for cal in calendars[a,b])
            stats[kind]+=1
    print(n,stats)


if __name__=='__main__':
    for n in (3,4):
        run(n)
```
