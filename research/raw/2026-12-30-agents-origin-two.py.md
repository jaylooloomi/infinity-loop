```python
from omit import cases,curve
from itertools import combinations

def test(n):
    rows={curve(g):g for g in cases(n)}
    T=[i for i in range(2,n//2) if 4*i!=n]
    examples={}
    for i,j in combinations(T,2):
        seen={}
        for s,g in rows.items():
            reduced=s[:i]+s[i+1:j]+s[j+1:]
            if reduced in seen:
                examples[i,j]=(seen[reduced],g)
                break
            seen[reduced]=g
    return set(combinations(T,2))-examples.keys(),examples

if __name__=='__main__':
    for n in range(10,39,2):
        absent,examples=test(n)
        print(n,len(examples),len(absent),sorted(absent)[:8])
        if n==16:print(examples)

def direct(g):
    n=sum(g)
    marks=sum(1<<sum(g[:k]) for k in range(4))
    neg=0
    for t in range(1,n//2+1):
        neg=((neg<<1)%(1<<n) | (neg>>(n-1)))^marks
        yield n-neg.bit_count()

if __name__=='__main__':
    count=0
    for n in range(6,102,2):
        m=n//2
        for i,j in combinations(range(2,m),2):
            a=(1,i-1,j-i,n-j)
            b=(1,i,j-i,n-j-1)
            diff=[y-x for x,y in zip(direct(a),direct(b))]
            assert diff==[2*((t==j)-(t==i)) for t in range(1,m+1)]
            count+=1
    print('direct checks',count)
```
