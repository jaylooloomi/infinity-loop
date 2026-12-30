```python
from release import *
def overlap(zones,a,b,u,v,n=30):
    for i in range(1,n+1):
        L=(i*T)*(1+u)+a
        H=(i*T+D[i-1])*(1+v)+b
        lo,hi=sorted((-L,-H))
        for k in range(-floor(hi/q),2-floor(lo/q)):
            l,h=lo+q*k,hi+q*k
            zones=[(c,d) for x,y in zones for c,d in [(x,min(y,l)),(max(x,h),y)] if d>c]
    return zones

def remove(zones,common):
    for l,h in common:
        zones=[(c,d) for x,y in zones for c,d in [(x,min(y,l)),(max(x,h),y)] if d>c]
    return zones

def search(rho,n):
    zones=[(0,10)]
    for u in [1,.9,.75,.5,0,-.5,-1]:
      for v in [-1,-.9,-.75,-.5,0,.5,1]:
       for x in [1,.95,.9,.8,.7,.6,.5,0]:
        for y in [-1,-.95,-.9,-.8,-.7,-.6,-.5,0]:
            common=overlap(zones,x,y,u*rho,v*rho,n)
            zones=remove(zones,common)
            if not zones: return []
    return zones
if __name__=='__main__':
 for r in [margin(8)+1e-13,1e-5,12e-6]:
    print(r,search(r,30))
```
