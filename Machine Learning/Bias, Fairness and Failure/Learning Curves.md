A model is not good enough. Would more data help, or is the model wrong for the job? A **learning curve** plots training and validation error against the amount of data.

**You need:** [[Cross-Validation]], [[Overfitting in Statistics]] and [[Bias, Variance and the Whole Picture]].

## Two different illnesses

A student who has only one rule scores the same however many examples they see. A student who memorises does well on what they saw and badly elsewhere, but improves as there is too much to memorise. More practice helps only the second.

## Reading the shape

| Curves | Diagnosis | Try |
| --- | --- | --- |
| both high and close | high bias | richer model or features |
| training low, validation much higher | high variance | more data, regularise |
| both near the noise level | as good as it gets | better data or a different target |

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n):
    x = rng.uniform(-1, 1, n)
    return x, np.sin(3 * x) + rng.normal(0, 0.3, n)
T, t = data(5000)

for degree in (1, 9):
    print("degree", degree)
    for n in (15, 30, 100, 1000):
        tr, va = [], []
        for _ in range(100):
            x, y = data(n)
            f = np.polynomial.Polynomial.fit(x, y, degree)
            tr.append(np.mean((f(x) - y) ** 2)); va.append(np.mean((f(T) - t) ** 2))
        print(f"  n={n:4}  train {np.median(tr):.3f}  validation {np.median(va):.3f}")
```

```output
degree 1
  n=  15  train 0.221  validation 0.289
  n=  30  train 0.233  validation 0.270
  n= 100  train 0.253  validation 0.258
  n=1000  train 0.254  validation 0.254
degree 9
  n=  15  train 0.028  validation 39.145
  n=  30  train 0.059  validation 0.182
  n= 100  train 0.081  validation 0.100
  n=1000  train 0.089  validation 0.092
```

The noise variance is 0.09. The straight line stalls far above it however much data arrives. The flexible model starts badly and closes in.

```bench
id: learning-curves
title: More data or a better model?
fallback: Change model flexibility and watch training and validation error as data grows.
```

## Practise

<details><summary>Train 2% error, validation 20%. First step?</summary>
More data or more regularisation.
</details>

## Key terms

* **Learning curve:** error against training size.
