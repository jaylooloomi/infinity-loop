```python
"""Exact weighted enumeration, binary messages. 0 means faithful."""
from fractions import Fraction as F
from itertools import product


def error(routes, p=F(1, 5), q=F(1, 5)):
    m = max(routes) + 1
    n = len(routes)
    assert n % 2 == 1
    mass = loss = pair = 0
    for state in product((0, 1), repeat=m+n):
        a, b = sum(state[:m]), sum(state[m:])
        w = p**a * (1-p)**(m-a) * q**b * (1-q)**(n-b)
        k = sum(state[src] ^ state[m+i] for i, src in enumerate(routes))
        mass += w
        loss += w * (2*k > n)
        pair += w * k / n
    assert mass == 1 and pair == p + q - 2*p*q
    return loss


if __name__ == '__main__':
    for routes in [(0,), (0,1,2), (0,0,1), (0,0,0)]:
        e = error(routes)
        print(routes, e, float(e))
    maj = lambda x: 3*x*x - 2*x**3
    assert error((0,1,2)) == maj(F(8,25))
    assert error((0,0,0)) == F(1,5) + F(3,5)*maj(F(1,5))
```
