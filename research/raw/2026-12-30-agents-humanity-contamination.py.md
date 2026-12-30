```python
"""R08. Independent contamination only in calibration triples."""
from calibrate import F, risk
s,d=F(13,25),F(217,625)
def risks(alpha,bound,policy='robust'):
    c=s-alpha*(s-d)
    gap=(1-bound)*(s-d) if policy=='robust' else s-d
    fp=risk(200,200,c,s,gap)[1]
    fn=risk(200,200,c,d,gap)[1]
    return 1-fp,fn

if __name__=='__main__':
    for a in [F(0),F(1,4),F(1,2),F(3,4)]:
        print(a,risks(a,F(3,4)),risks(a,F(3,4),'fixed'))
    gap=s-d
    eps=gap/(1+gap)
    assert F(1,4)<=d<s<s+gap<=1
    assert (1-eps)*s+eps==(1-eps)*(s+gap)
    print('collision',eps,(1-eps)*s+eps,s)
```
