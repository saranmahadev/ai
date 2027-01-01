Classical theory says test error falls and then rises as a model grows. Very large models often do something else: the error peaks where the model can only just fit the training data, then **falls again**.

**You need:** [[Bias, Variance and the Whole Picture]] and [[Overfitting in Statistics]].

![Test error falls, rises to a sharp peak where parameters equal examples, then falls again.](_figures/double-descent.svg)

## The classical picture first

With few parameters a model is too stiff to follow the pattern. With about as many parameters as data points it can thread every point, noise and all. The textbook advice was to stop in between.

## Reproduce it

40 noisy training points, a model using the first p of 200 random features, and the smallest-norm fit:

```python
import numpy as np

def test_error(p, n=40, total=200, trials=200):
    rng = np.random.default_rng(0)
    errors = []
    for _ in range(trials):
        beta = rng.normal(size=total); beta /= np.linalg.norm(beta)
        X, T = rng.normal(size=(n, total)), rng.normal(size=(500, total))
        y = X @ beta + rng.normal(0, 0.3, n)
        w = np.linalg.lstsq(X[:, :p], y, rcond=None)[0]        # smallest-norm solution
        errors.append(np.mean((T[:, :p] @ w - T @ beta) ** 2))
    return float(np.median(errors))

for p in (5, 20, 35, 40, 45, 80, 200):
    print(f"{p:3} parameters: test error {test_error(p):6.2f}")
```

```output
  5 parameters: test error   1.13
 20 parameters: test error   1.87
 35 parameters: test error   6.20
 40 parameters: test error  53.00
 45 parameters: test error   6.81
 80 parameters: test error   1.48
200 parameters: test error   0.83
```

```bench
id: double-descent
title: Test error as model capacity crosses the interpolation threshold
fallback: Change the number of parameters and watch test error peak near the number of examples and fall again.
```

## Why the peak

At p = n there is exactly one way to fit every point, noise included, and it needs wild weights. With p far above n there are many ways, and the fitting method picks a **small** one.

## Reading the curve

Error starts at 1.13 with 5 parameters, rises to 53 at exactly 40 parameters for 40 points, then falls to 0.83 at 200, better than the small model. So "more parameters" hurt badly in one region and helped beyond it.

## What it does and does not mean

* A huge model can memorise: networks fit random labels perfectly ([Zhang and others, 2016](https://arxiv.org/abs/1611.03530)). Capacity alone does not explain why they generalise on real data.
* The optimiser's preferences (**implicit regularisation**) matter.
* Explicit regularisation flattens the peak. "Bigger is always better" does not follow.

Sources: [Belkin and others, 2018](https://arxiv.org/abs/1812.11118); [Nakkiran and others, 2019](https://arxiv.org/abs/1912.02292).

## Practise

<details><summary>Where is the dangerous region?</summary>
Around the point where the model can only just fit the training set.
</details>

## Key terms

* **Interpolation threshold:** the size at which training data can be fitted exactly.
