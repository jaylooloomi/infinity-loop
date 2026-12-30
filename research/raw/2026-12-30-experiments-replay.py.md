```python
"""Re-run stand-alone research scripts from the repository root."""
from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parents[1]
scripts=sorted(root.glob('agents/*/*.py'))+sorted(root.glob('experiments/*.py'))
failed=[]
for p in scripts:
    if p.resolve()==Path(__file__).resolve(): continue
    try:
        run=subprocess.run([sys.executable,'-B',str(p)],cwd=root,capture_output=True,text=True,timeout=60)
        print(p.relative_to(root),run.returncode,flush=True)
        if run.returncode:
            failed.append(p)
            print(run.stderr[-1000:])
    except subprocess.TimeoutExpired:
        failed.append(p)
        print(p,'timed out')
if failed:sys.exit(str(failed))
```
