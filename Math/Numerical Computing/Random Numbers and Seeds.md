A computer's "random" numbers come from a deterministic **pseudo-random generator**. Give it the same **seed** and it repeats exactly.

**You need:** [[Rounding, Absolute Value and Modulo]], [[Continuous Distributions]] and [[Sequences and Series]].

## A tiny generator

Each state is computed from the last.

```python
def lcg(seed, a=5, c=3, m=16):
    x = seed
    while True:
        x = (a * x + c) % m
        yield x

g = lcg(7)
print([next(g) for _ in range(18)])
```

```output
[6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1]
```

With only 16 states it must repeat after 16. Real generators have enormous periods: NumPy's default is PCG64, and Python's `random` uses the Mersenne Twister.

## A very long printed list

A seed is a page number in an enormous fixed book of digits that look random. Same page, same numbers. That is why a seeded experiment can be repeated.

## Seeds

```python
import numpy as np
a = np.random.default_rng(42).integers(0, 100, 5)
b = np.random.default_rng(42).integers(0, 100, 5)
c = np.random.default_rng(43).integers(0, 100, 5)
print(a, b, c)
```

```output
[ 8 77 65 43 43] [ 8 77 65 43 43] [50 65 40  4 57]
```

Pass a generator object around rather than relying on hidden global state.

## Independent streams

For parallel workers, derive child seeds instead of using seed + 1, seed + 2.

```python
children = np.random.SeedSequence(42).spawn(3)
print([int(np.random.default_rng(s).integers(100)) for s in children])
```

```output
[49, 7, 70]
```

## One seed proves little

A result can depend heavily on the seed.

```python
def accuracy(seed, n=200, true=0.80):
    return np.random.default_rng(seed).binomial(n, true) / n

scores = [accuracy(s) for s in range(10)]
print(min(scores), max(scores), round(float(np.mean(scores)), 3))
```

```output
0.745 0.845 0.801
```

Report several seeds with their spread. Picking the best one is cheating.

## Why runs still differ

Parallel additions in varying order, some GPU operations, data-loader timing and library versions. Exact reproducibility needs deterministic settings, and may cost speed.

## Not for secrets

These generators are predictable. For passwords and keys use a cryptographic source, such as Python's `secrets`.

## Practise

<details><summary>What should you record to repeat an experiment?</summary>
Code version, data version, settings, seeds and library versions.
</details>

## Key terms

* **Seed:** the starting state.
* **Period:** how long before the sequence repeats.
