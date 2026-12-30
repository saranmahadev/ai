Floating-point addition is not associative: the order changes the result. Over millions of terms the difference matters.

**You need:** [[Numerical Stability]].

## Order matters

```python
print((0.1 + 0.2) + 0.3, 0.1 + (0.2 + 0.3))
```

```output
0.6000000000000001 0.6
```

## A long sum in float32

Add 0.1 a million times.

```python
import math
import numpy as np

values = np.full(1_000_000, 0.1, dtype=np.float32)

def naive(v):
    total = np.float32(0)
    for x in v:
        total += x
    return float(total)

def kahan(v):
    total = carry = np.float32(0)
    for x in v:
        y = x - carry
        t = total + y
        carry = (t - total) - y          # what was lost in t
        total = t
    return float(total)

def pairwise(v):
    if len(v) <= 1024:
        return np.float32(naive(v))
    half = len(v) // 2
    return pairwise(v[:half]) + pairwise(v[half:])

exact = math.fsum(float(x) for x in values)
for name, result in (("naive", naive(values)), ("pairwise", float(pairwise(values))), ("kahan", kahan(values))):
    print(f"{name:9} {result:12.2f}   error {abs(result - exact):.2f}")
```

```output
naive        100958.34   error 958.34
pairwise      99999.05   error 0.95
kahan        100000.00   error 0.00
```

A running total soon dwarfs each new term, so each addition is rounded hard. **Pairwise** summation adds numbers of similar size; NumPy's `sum` uses it. **Kahan** summation carries the lost part forward.

## Pennies into a fortune

A balance kept to a few digits ignores a penny added to a million. Add the pennies together first and they survive.

## In AI

Parallel hardware adds in an order that may differ between runs, so two identical training runs can drift apart. Models often compute in low precision but **accumulate** in float32.

## Practise

<details><summary>Which order is better for adding positive numbers of very different sizes?</summary>
Smallest first.
</details>

## Key terms

* **Kahan summation:** tracking the rounding error of each addition.
