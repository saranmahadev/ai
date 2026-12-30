**Covariance** says whether two quantities rise together. **Correlation** rescales it to lie between −1 and 1, so that it can be compared.

**You need:** [[Describing Data]], [[Variance and Standard Deviation]] and [[Dot Product]].

## Definitions

$$\mathrm{cov}(x,y) = \frac1{n-1}\sum_i (x_i-\bar x)(y_i-\bar y), \qquad r = \frac{\mathrm{cov}(x,y)}{s_x s_y}$$

r is the cosine of the angle between the two centred data vectors, which is why it cannot leave the range −1 to 1.

```python
import numpy as np

def tickets(n=400, seed=7, randomised=True):
    rng = np.random.default_rng(seed)
    hard = rng.random(n) < 0.3
    chance_new = 0.5 if randomised else np.where(hard, 0.2, 0.8)
    new = rng.random(n) < chance_new
    minutes = np.exp(rng.normal(np.log(20) + 0.7 * hard - 0.15 * new, 0.5))
    solved = rng.random(n) < 0.70 - 0.25 * hard + 0.05 * new
    return hard, new, minutes, solved

hard, new, minutes, solved = tickets()
h, t = hard.astype(float), np.log(minutes)
a, b = h - h.mean(), t - t.mean()
print(round(float(a @ b / np.linalg.norm(a) / np.linalg.norm(b)), 3), round(float(np.corrcoef(h, t)[0, 1]), 3))
print(round(float(np.corrcoef(h, solved)[0, 1]), 3))
```

```output
0.525 0.525
-0.199
```

```bench
id: correlation-slider
title: What does r look like?
fallback: Change the correlation and see how the cloud of points tightens or loosens.
```

## Above and below average together

For each point ask whether x and y are on the same side of their averages. Same side adds a positive product, opposite sides a negative one. Covariance is the average verdict.

## What r misses

It measures **straight-line** association only.

```python
x = np.linspace(-3, 3, 101)
print(round(float(np.corrcoef(x, x ** 2)[0, 1]), 3))
print(round(float(np.corrcoef(x, np.exp(3 * x))[0, 1]), 3))
```

```output
-0.0
0.543
```

A perfect curve can score zero or well below one. **Spearman's** correlation, computed on ranks, measures any steadily rising or falling relationship.

```python
rank = lambda v: np.argsort(np.argsort(v))
print(round(float(np.corrcoef(rank(x), rank(np.exp(3 * x)))[0, 1]), 3))
```

```output
1.0
```

One outlier can also create or destroy a correlation, and r says nothing about the size of the slope.

## Practise

<details><summary>Does changing minutes to seconds change r?</summary>
No. It changes the covariance, not the correlation.
</details>

## Key terms

* **Correlation coefficient:** standardised covariance.
* **Spearman correlation:** correlation of ranks.
