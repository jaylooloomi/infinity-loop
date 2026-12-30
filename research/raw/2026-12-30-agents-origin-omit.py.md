```python
from gaps import cases,key
def curve(g):
    n=sum(g)
    w=dict(key(g))
    seq=[n,n-4]
    for t in range(1,n//2):
        seq.append(2*seq[-1]-seq[-2]+2*w.get(t,0))
    return tuple(seq)
def omissions(n):
    records={curve(g):g for g in cases(n)}
    essential={}
    for t in range(2,n//2+1):
        seen={}
        for s,g in records.items():
            k=s[:t]+s[t+1:]
            if k in seen:
                essential[t]=(seen[k],g)
                break
            seen[k]=g
    return essential
if __name__=='__main__':
    for n in range(6,45):
        e=omissions(n)
        print(n,'omittable',sorted(set(range(2,n//2+1))-e.keys()))
        if n in (12,17,20):print(e)

def witness(n,t):
    # signs around a ring, either choice at index 0
    m=n//2
    assert 2<=t<=m
    def signs(z):
        if n%2:
            if t<m:
                return [z]+[1 if i!=t else -1 for i in range(1,m+1)]+[-1]*m
            return [z,1]+[-1]*(m-2)+[1]+[1]*(m-1)+[-1]
        if t==m:
            if m==3:
                return None
            return [z,1]+[-1]*(m-2)+[1]+[1]*(m-2)+[-1]
    def gaps(s):
        marks=[i for i in range(n) if s[i]!=s[i-1]]
        assert len(s)==n and len(marks)==4
        return tuple((marks[(i+1)%4]-marks[i])%n for i in range(4))
    if n%2 or t==m and m>=4:
        return tuple(gaps(signs(z)) for z in (1,-1))
    if t==m: return ((1,1,2,2),(1,2,1,2))
    if (n,t)==(8,3): return ((1,1,3,3),(1,2,1,4))
    if n==8: return ((1,1,1,5),(1,2,3,2))
    assert 4*t==n and t>=3
    return ((1,t-1,2*t+1,t-1),(1,t,2*t-1,t))

if __name__=='__main__':
    for n in range(6,151):
        for t in range(2,n//2+1):
            if n%2==0 and 2*t!=n and 4*t!=n and (n,t)!=(8,3): continue
            x,y=witness(n,t)
            assert [i for i,(a,b) in enumerate(zip(curve(x),curve(y))) if a!=b]==[t],(n,t,x,y)
```
