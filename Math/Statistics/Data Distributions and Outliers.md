Two datasets can share a mean and standard deviation and look nothing alike. The **shape** of the data, and its odd points, decide which methods make sense.

**You need:** [[Describing Data]] and [[Continuous Distributions]].

## Look at the shape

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
counts, edges = np.histogram(minutes, bins=8, range=(0, 120))
for c, lo in zip(counts, edges):
    print(f"{lo:5.0f}+ {'#' * int(c // 4)} {c}")
print("beyond 120:", int((minutes > 120).sum()))
```

```output
    0+ ######################## 98
   15+ ############################################## 187
   30+ ################# 70
   45+ ##### 21
   60+ #### 16
   75+  3
   90+  1
  105+  3
beyond 120: 1
```

A long tail to the right: **right-skewed**, as times, incomes and counts often are.

```bench
id: histogram-bins
title: Shape, bins and outliers
fallback: Change the number of bins and add outliers to see how the picture of the data changes.
```

**Try this**

1. Use very few bins, then very many.
2. Add an outlier and watch what it does to the scale.

## Reading the text histogram

Most tickets take under 45 minutes, and a few take over 100. The tail stretches the mean above the typical value, which is the usual sign of right skew.

## A transformation can help

Logarithms turn multiplicative differences into additive ones.

```python
def skew(x):
    z = (x - x.mean()) / x.std()
    return round(float(np.mean(z ** 3)), 2)
print("raw", skew(minutes), " log", skew(np.log(minutes)))
```

```output
raw 2.24  log 0.23
```

## Outliers

A common flag is anything more than 1.5 interquartile ranges beyond the quartiles. A flag is a question, not a verdict.

```python
q1, q3 = np.percentile(minutes, [25, 75])
fence = q3 + 1.5 * (q3 - q1)
print(round(float(fence), 1), int((minutes > fence).sum()))
q1, q3 = np.percentile(np.log(minutes), [25, 75])
print(int((np.log(minutes) > q3 + 1.5 * (q3 - q1)).sum()))
```

```output
57.4 27
5
```

On the raw scale many points look extreme; on the log scale they are ordinary members of a skewed distribution.

| The odd value is | Do |
| --- | --- |
| a recording error | correct or remove, and write down why |
| a different population | analyse separately |
| real and rare | keep it; use robust summaries |

Never delete points merely because they spoil a result.

## Anscombe's lesson

In 1973 Francis Anscombe published four small datasets with nearly identical means, variances, correlation and fitted line, and completely different plots. Plot before you summarise.

## Practise

<details><summary>Which is larger in right-skewed data, mean or median?</summary>
Usually the mean.
</details>

## Key terms

* **Skew:** lack of symmetry.
* **Outlier:** a point far from the rest.
