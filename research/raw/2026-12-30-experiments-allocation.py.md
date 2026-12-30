```python
from sys import path
from pathlib import Path
path.insert(0,str(Path(__file__).resolve().parents[1]/'agents'/'humanity'))
from calibrate import risk,F
s,d=F(52,100),F(3472,10000)
print(min((max(risk(m,400-m,s,d,s-d)[:2]),m) for m in range(1,400)))
```
