```python
"""Exact finite-prefix prediction for binary sequences of period <= p."""
from itertools import product
from collections import defaultdict


def sequences(p):
    # Every competing word is observed at the same time origin.
    words = {}
    for d in range(1, p+1):
        for bits in product('01', repeat=d):
            root = ''.join(bits)
            seq = (root * (2*p))[:2*p]
            words.setdefault(seq, root)
    return words


def ambiguous(words, n):
    choices = defaultdict(dict)
    for seq, root in words.items():
        choices[seq[:n]][seq[n]] = root
    return {s:pair for s,pair in choices.items() if len(pair)==2}


if __name__ == '__main__':
    for p in range(2,11):
        w = sequences(p)
        longest = max(n for n in range(2*p) if ambiguous(w,n))
        assert longest == 2*p-3
        example = ambiguous(w,longest)
        s = min(example)
        print(p, len(w), longest, len(example), s, example[s])
```
