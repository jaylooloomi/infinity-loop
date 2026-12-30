```python
from release import *
def cover(z,N,M,rho=1e-5):
    delta=(q+2*jitter+(1+rho)*1000*refined(5,.1)[0])/(N*T)
    intervals=[]
    for i in range(5,M+1):
        t=i*T
        delay=D[min(i,20)-1]-.001 # monotone lower bound
        for k in range(floor((z+t*(1-rho))/q),floor((z+t*(1+rho)+10)/q)+1):
            lo=(k*q-z+jitter)/(t+delay)-1+delta
            hi=(k*q-z-jitter)/t-1
            if lo<hi: intervals.append((lo,hi,i))
    end=-rho
    used=[]
    for l,h,i in sorted(intervals):
        if l<end<h:
            end=h
            used.append(i)
        if end>rho: return used
    return None
if __name__=='__main__':
    for N in (2000,5000,10000,20000,50000):
        for z in [i/10 for i in range(10,90)]:
            used=cover(z,N,300)
            if used:
                print('ok',N,z,len(used),max(used));break
    assert cover(2.1,5000,110)==[25,49,8]
    for i in [25,49,8]:
        delta=14.602/(5000*T)
        d=D[min(i,20)-1]-.001
        y=i*T
        k=round((2.1+y+1)/10)
        print(i,k,((10*k-2.1+1)/(y+d)-1+delta)*1e6,((10*k-2.1-1)/y-1)*1e6)
```
