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

## Checking the promise

A method that claims 95% can be tested by simulation, where the true mean is known to be 50.

```python
def coverage(n, factor, trials=20_000):
    r = np.random.default_rng(1)
    data = r.normal(50, 10, (trials, n))
    half = factor * data.std(axis=1, ddof=1) / np.sqrt(n)
    return np.mean(np.abs(data.mean(axis=1) - 50) <= half)

print(f"n=5,  using 1.96: {coverage(5, 1.96):.1%}")
print(f"n=5,  using 2.78: {coverage(5, 2.776):.1%}")
print(f"n=50, using 1.96: {coverage(50, 1.96):.1%}")
```

```output
n=5,  using 1.96: 88.1%
n=5,  using 2.78: 95.2%
n=50, using 1.96: 94.3%
```

With 5 observations, using 1.96 captures the truth far less often than promised, because s itself is a shaky estimate of the spread. Student's t value repairs it. By 50 observations the difference has mostly gone.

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

Where the simple form breaks, and what Wilson gives instead:

```python
def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    return max(0.0, centre - half), centre + half

for k, n in ((0, 20), (1, 20), (139, 207)):
    p = k / n
    half = 1.96 * (p * (1 - p) / n) ** 0.5
    low, high = wilson(k, n)
    print(f"{k:3} of {n}: simple [{p - half:.3f}, {p + half:.3f}]   Wilson [{low:.3f}, {high:.3f}]")
```

```output
  0 of 20: simple [0.000, 0.000]   Wilson [0.000, 0.161]
  1 of 20: simple [-0.046, 0.146]   Wilson [0.009, 0.236]
139 of 207: simple [0.608, 0.735]   Wilson [0.605, 0.732]
```

With no successes in 20 trials the simple interval has zero width, claiming certainty that the rate is exactly 0, and with one success it dips below zero. Wilson's stays sensible. With plenty of data away from the edges, the two agree closely. This matters when reporting an error rate of "0 failures out of 20 tests": the true rate could well be above 10%.

## Narrowing it

Width falls like 1/√n: half the width costs four times the data.

## Practise

<details><summary>An interval for a difference includes zero. Is the difference zero?</summary>
Not shown. The data is compatible with no effect and also with the other values inside.
</details>

## Key terms

* **Standard error:** the standard deviation of an estimate.
* **Coverage:** how often the method's intervals contain the truth.
