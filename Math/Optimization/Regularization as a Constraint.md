**Regularisation** discourages large weights, either by adding a penalty or by limiting the weights to a region. The two are the same thing seen twice.

**You need:** [[Norms and Distance]], [[Constraints and Lagrange Multipliers]] and [[Loss Functions]].

## Two forms

Minimise L(w) + λR(w), or minimise L(w) subject to R(w) ≤ t. λ is the multiplier for the limit t: a larger λ means a smaller region.

## Why L1 gives zeros

![Loss contours meeting a circular region at a point with both weights non-zero, and a diamond region at a corner where one weight is zero.](_figures/l1-l2.svg)

A diamond has corners on the axes, and growing contours often hit a corner first. A circle has none.

```bench
id: penalty-circle
title: The leash on the weights
fallback: Change the penalty strength and watch the solution move for round and diamond-shaped limits.
```

## In one dimension

For (w − a)² plus a penalty, set the derivative to zero.

* **L2** (λw²): w = a/(1 + λ). Shrinks in proportion, never to zero.
* **L1** (λ\|w\|): w = sign(a)·max(\|a\| − λ/2, 0). Subtracts a fixed amount and stops at zero (**soft thresholding**).

```python
import numpy as np
a = np.array([3.0, 1.0, 0.4, -0.2])
lam = 1.0
print("L2", a / (1 + lam))
print("L1", np.sign(a) * np.maximum(np.abs(a) - lam / 2, 0) + 0.0)
```

```output
L2 [ 1.5  0.5  0.2 -0.1]
L1 [2.5 0.5 0.  0. ]
```

## Reading the thresholds

L2 halves every weight, keeping all four. L1 subtracts 0.5 from each size and sets the two small ones to exactly zero. One shrinks, the other selects.

## On data

Two nearly identical features let the weights run to large opposite values. A small penalty prevents it.

```python
rng = np.random.default_rng(0)
x1 = rng.normal(size=30)
X = np.column_stack([x1, x1 + rng.normal(0, 0.01, 30)])
y = x1 + rng.normal(0, 0.3, 30)
for lam in (0.0, 0.1, 10.0):
    w = np.linalg.solve(X.T @ X + lam * np.eye(2), X.T @ y)
    print(lam, np.round(w, 2))
```

```output
0.0 [-6.53  7.59]
0.1 [0.43 0.6 ]
10.0 [0.41 0.41]
```

## Practicalities

Scale features first, or the penalty falls unevenly. Usually leave the intercept out. Choose λ on held-out data. L2 is **ridge** (and weight decay); L1 is the **lasso** ([Tibshirani, 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x)).

## Practise

<details><summary>Which would you use to select a few features from thousands?</summary>
L1, or a mix of the two (elastic net).
</details>

## Key terms

* **Ridge:** L2-penalised least squares.
* **Lasso:** L1-penalised least squares.
