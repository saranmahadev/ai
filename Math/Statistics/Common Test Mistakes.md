Most false findings come not from arithmetic but from how the analysis was run: many tries, peeking, and choosing after seeing.

**You need:** [[Hypothesis Testing and P-values]] and [[Independence]].

## Many tests

With α = 0.05 and 20 tests of nothing, the chance of at least one "finding" is 1 − 0.95²⁰.

```python
import numpy as np
rng = np.random.default_rng(0)
p = rng.random((20_000, 20))                 # p-values are uniform when the null is true
print(round(float(np.mean((p < 0.05).any(axis=1))), 3), round(1 - 0.95 ** 20, 3))
print("Bonferroni", round(float(np.mean((p < 0.05 / 20).any(axis=1))), 3))
```

```output
0.641 0.642
Bonferroni 0.05
```

**Bonferroni** divides α by the number of tests. It is strict. **Benjamini–Hochberg** (1995) instead controls the expected share of false findings among those you declare: sort the p-values and accept up to the largest one below its rank × α/m.

```python
def benjamini_hochberg(p, alpha=0.05):
    order = np.argsort(p)
    ok = np.nonzero(p[order] <= alpha * np.arange(1, len(p) + 1) / len(p))[0]
    return 0 if len(ok) == 0 else int(ok[-1] + 1)

p = np.array([0.001, 0.008, 0.012, 0.022, 0.21, 0.34, 0.48, 0.62, 0.74, 0.91])
print("below 0.05:", int((p < 0.05).sum()), " Bonferroni:", int((p < 0.005).sum()), " BH:", benjamini_hochberg(p))
```

```output
below 0.05: 4  Bonferroni: 1  BH: 3
```

## Why many tries find something

Each test of nothing has a small chance of looking like something. Buy enough lottery tickets and one wins; report only that one and it looks like skill.

## Peeking

Testing after every batch and stopping at the first "significant" result.

```python
a = rng.binomial(100, 0.5, size=(10_000, 20)).cumsum(axis=1)
b = rng.binomial(100, 0.5, size=(10_000, 20)).cumsum(axis=1)     # no real difference
n = 100 * np.arange(1, 21)
pool = (a + b) / (2 * n)
z = (b - a) / n / np.sqrt(2 * pool * (1 - pool) / n)
print("test once at the end", round(float(np.mean(np.abs(z[:, -1]) > 1.96)), 3))
print("peek 20 times       ", round(float(np.mean((np.abs(z) > 1.96).any(axis=1))), 3))
```

```output
test once at the end 0.05
peek 20 times        0.256
```

Fix the sample size in advance, or use a **sequential** method designed for repeated looks.

## Choosing afterwards

Trying several metrics, subgroups or exclusions and reporting the one that worked is **p-hacking**. So is inventing the hypothesis after seeing the data. Write the plan down first and report everything you tried.

## The same traps in model work

Tuning on the test set, reporting the best of many random seeds, and picking the benchmark where your model wins.

## Practise

<details><summary>One of 40 features correlates with churn at p = 0.02. Impressed?</summary>
No. About two would be expected by chance.
</details>

## Key terms

* **False discovery rate:** the expected share of declared findings that are false.
* **p-hacking:** searching analyses until one is significant.
