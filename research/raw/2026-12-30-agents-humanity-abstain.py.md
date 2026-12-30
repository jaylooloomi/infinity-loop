```python
"""R13. 0/1 answers, 2 abstention. All oracle decisions can abstain."""
from regret import models, F, product
from math import lcm
policies=list(product(range(4),product(range(3),repeat=4)))
def build(p):
    scale=lcm(*(w.denominator for w in p.values()))
    costs=[]
    for i,t in policies:
        wrong=omit=0
        for r,w in p.items():
            a=t[r[i]]
            if a==2: omit+=int(w*scale)
            elif a!=(r[1]<r[2]): wrong+=int(w*scale)
        costs.append((wrong,omit))
    # A dominated line cannot control the oracle minimum for c>=0
    visible=[(a,b) for a,b in set(costs) if not any(x<=a and y<=b and (a,b)!=(x,y) for x,y in set(costs))]
    return scale,costs,visible
def solve(allcosts,c):
    loss=[F(0)]*len(policies)
    for scale,costs,visible in allcosts:
        base=min(a+c*b for a,b in visible)
        for i,(a,b) in enumerate(costs):
            loss[i]=max(loss[i],(a+c*b-base)/scale)
    best=min(loss)
    return best,[policies[i] for i,l in enumerate(loss) if l==best]
def intervals(allcosts,target):
    # Regret <= target iff every strategy-to-oracle comparison is <= target
    for i,q in enumerate(policies):
        lo,hi=F(0),F(1)
        for scale,costs,visible in allcosts:
            a,b=costs[i]
            for x,y in visible:
                rhs=target*scale+x-a
                if b>y: hi=min(hi,rhs/(b-y))
                elif b<y: lo=max(lo,rhs/(b-y))
                elif rhs<0: hi=F(-1)
            if lo>hi: break
        if lo<=hi: yield lo,hi,q
if __name__=='__main__':
    allcosts=[build(p) for p in models.values()]
    for c in [F(1,5),F(1,4),F(1,3),F(2,5),F(1,2),F(3,5)]:
        best,qs=solve(allcosts,c)
        print(c,best,qs[:2],len(qs))
    possible=sorted(intervals(allcosts,F(119,1005)))
    print('feasible',len(possible))
    last=F(-1)
    for lo,hi,q in possible:
        if hi>last:
            print(lo,hi,q)
            last=hi
    rule=policies.index((1,(1,2,2,0)))
    assert max(hi for lo,hi,q in possible)==F(1317,3350)
    assert (F(0),F(1317,3350),policies[rule]) in possible
    omit=[F(costs[rule][1],s) for s,costs,_ in allcosts]
    print('abstention range',min(omit),max(omit))
```
