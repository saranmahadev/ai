With many features and little data, a linear model can fit noise with large weights. **Regularisation** charges for weight size.

**You need:** [[Logistic Regression as a Classifier]], [[Regularization as a Constraint]] and [[The Curse of Dimensionality]].

## A budget on the weights

Regularisation says: fit the data, but every unit of weight costs something. A weight is kept large only if it earns its price.

## The two penalties

$$\text{ridge: } \|Xw - y\|^2 + \lambda\|w\|_2^2 \qquad \text{lasso: } \|Xw - y\|^2 + \lambda\|w\|_1$$

Ridge has a formula, w = (XᵀX + λI)⁻¹Xᵀy. Lasso has a kink at zero and no formula, but one weight at a time is easy: **soft-threshold** it.

![A circular constraint region is touched away from the axes; a diamond is touched at a corner, where one weight is zero.](_figures/shapes.svg)

The diamond's corners lie on the axes, which is why lasso produces exact zeros.

## Both, from scratch

20 features, 3 of which matter, 30 examples.

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n):
    X = rng.normal(size=(n, 20))
    true = np.zeros(20); true[:3] = [3, -2, 1.5]
    return X, X @ true + rng.normal(0, 2, n)
(X, y), (T, t) = data(30), data(2000)

def ridge(lam):
    return np.linalg.solve(X.T @ X + lam * np.eye(20), X.T @ y)

def lasso(lam, sweeps=500):
    w = np.zeros(20)
    for _ in range(sweeps):
        for j in range(20):
            rho = X[:, j] @ (y - X @ w + X[:, j] * w[j])     # what feature j could explain
            w[j] = np.sign(rho) * max(abs(rho) - lam / 2, 0) / (X[:, j] @ X[:, j])
    return w

def show(name, w):
    print(f"{name:12} test RMSE {np.sqrt(np.mean((T @ w - t) ** 2)):.2f}  nonzero {np.sum(np.abs(w) > 1e-8):2}  first three {np.round(w[:3], 2)}")

show("none", ridge(0))
for lam in (1, 10):
    show(f"ridge {lam}", ridge(lam))
for lam in (10, 40, 150):
    show(f"lasso {lam}", lasso(lam))
```

```output
none         test RMSE 3.65  nonzero 20  first three [ 2.35 -2.58  2.69]
ridge 1      test RMSE 3.26  nonzero 20  first three [ 2.04 -2.39  2.22]
ridge 10     test RMSE 3.11  nonzero 20  first three [ 1.15 -1.47  1.02]
lasso 10     test RMSE 2.63  nonzero 13  first three [ 1.95 -2.29  1.71]
lasso 40     test RMSE 2.89  nonzero  5  first three [ 1.27 -1.46  0.43]
lasso 150    test RMSE 4.39  nonzero  0  first three [ 0. -0.  0.]
```

A moderate penalty helps a great deal; too large a one removes real signal. Lasso finds a small set, which may include a few noise features.

```bench
id: ridge-lasso-path
title: Watch the weights shrink
fallback: Raise the penalty strength and watch ridge shrink weights and lasso zero them.
```

## Reading the rows

With no penalty the test error is 3.65. Ridge shrinks all 20 weights and reaches 3.11. Lasso at 10 keeps 13 and reaches 2.63, better here because only 3 features truly matter. At 150 every weight is zero and the error jumps to 4.39.

## Using them

Standardise features first, leave the intercept unpenalised, and choose λ by [[Cross-Validation]]. Ridge is the better default when many features each help a little; **elastic net** mixes both. Ridge is also what a Gaussian prior on weights gives, and lasso a Laplace prior.

## Practise

<details><summary>Why scale features before penalising?</summary>
A feature in small units needs a large weight and is penalised more for no good reason.
</details>

## Key terms

* **L2, L1 penalty:** sum of squares, sum of absolute values.
* **Soft-thresholding:** shrink toward zero and stop there.
