```python
from release import *

def extend(lines,t,k,l,h):
    low,high=k*q-t,(k+1)*q-t
    for s,a,b in lines:
        l=max(l,(low-b)/(t-s))
        h=min(h,(high-a)/(t-s))
        if l>h:
            return None
    return lines+[(t,low,high)],l,h

def feasible(z,rho,steps,debug=False):
    start=([(0,z-1,z+1)],-rho,rho)
    layer=[(start,start)]
    for i in steps:
        t=T*i
        nxt=[]
        for a,b in layer:
            for k in range(floor((z-1+t*(1-rho))/q),floor((z+1+t*(1+rho))/q)+1):
                A=extend(a[0],t,k,*a[1:])
                B=extend(b[0],t+D[i-1],k,*b[1:])
                if A and B: nxt.append((A,B))
        layer=nxt
        if debug: print(i,len(layer))
        if not layer: return i
    return None

if __name__=='__main__':
    from itertools import combinations
    for z in [2.3,2.4,2.5,5.13]:
        for r in [10,12,15,20]:
            i=feasible(z,r*1e-6,range(1,31))
            print(z,r,i)
            if i:
                print(next((x for j in range(2,5) for x in combinations(range(1,i+1),j) if x[-1]==i and feasible(z,r*1e-6,x)),None))
```
