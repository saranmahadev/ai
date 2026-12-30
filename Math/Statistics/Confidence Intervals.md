An estimate without its uncertainty is half a result. A **confidence interval** is a range computed from data by a method that captures the truth a stated share of the time.

**You need:** [[Central Limit Theorem]], [[Estimation and Bias]] and [[Continuous Distributions]].

## Built from the standard error

The sample mean is roughly normal around the true mean, so

$$\bar x \pm 1.96 \cdot \frac{s}{\sqrt n}$$

is a 95% interval for large samples. For small samples use Student's t value in place of 1.96, which is wider (2.26 for 10 observations).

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
x = np.log(minutes)

def interval(v):
    half = 1.96 * v.std(ddof=1) / np.sqrt(len(v))
    return v.mean() - half, v.mean() + half

diff = x[new].mean() - x[~new].mean()
se = np.sqrt(x[new].var(ddof=1) / new.sum() + x[~new].var(ddof=1) / (~new).sum())
low, high = diff - 1.96 * se, diff + 1.96 * se
print("difference in log-minutes", round(float(diff), 3), "interval", np.round([low, high], 3))
print("as a time ratio", np.round(np.exp([diff, low, high]), 3))
```

```output
difference in log-minutes -0.139 interval [-0.253 -0.026]
as a time ratio [0.87  0.777 0.974]
```

The true ratio is e^(−0.15) = 0.86.

## What 95% means

It is a property of the **method**. Repeat the study many times and about 95% of the intervals contain the truth. Any one interval either does or does not.

```bench
id: ci-capture
title: Do 95% of intervals capture the truth?
fallback: Draw many samples and count how many of their intervals contain the true value.
```

## Reading the interval

The log-time difference is −0.139 with range −0.253 to −0.026. As a ratio, the new tool takes 0.87 of the time, plausibly between 0.78 and 0.97. The interval excludes 1, so a speed-up is supported, though its size is quite uncertain.

## Proportions

```python
k, n = int(solved[new].sum()), int(new.sum())
p = k / n
print(k, n, round(p, 3), "±", round(1.96 * (p * (1 - p) / n) ** 0.5, 3))
```

```output
139 207 0.671 ± 0.064
```

This simple form fails near 0 or 1 and for small n; the **Wilson** interval behaves much better.

## Narrowing it

Width falls like 1/√n: half the width costs four times the data.

## Practise

<details><summary>An interval for a difference includes zero. Is the difference zero?</summary>
Not shown. The data is compatible with no effect and also with the other values inside.
</details>

## Key terms

* **Standard error:** the standard deviation of an estimate.
* **Coverage:** how often the method's intervals contain the truth.
