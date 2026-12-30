**Feature engineering** builds better inputs from the raw ones, so that a simple model can express the pattern.

**You need:** [[Encoding Categories]] and [[Functions AI Loves]].

## One column changes everything

One class sits inside a ring of the other. No straight line separates them in (x, y). In x² + y², a single cut does.

![Points of one class surrounded by a ring of the other; no line separates them, but a circle does.](_figures/ring.svg)

```python
import numpy as np
rng = np.random.default_rng(0)
def ring(n):
    label = rng.integers(0, 2, n)
    radius = np.where(label == 0, rng.uniform(0, 0.6, n), rng.uniform(0.9, 1.4, n))
    angle = rng.uniform(0, 2 * np.pi, n)
    return np.column_stack([radius * np.cos(angle), radius * np.sin(angle)]), label

def fit_logistic(A, y, steps=3000, rate=0.5):
    w = np.zeros(A.shape[1])
    for _ in range(steps):
        w -= rate * A.T @ (1 / (1 + np.exp(-A @ w)) - y) / len(y)
    return w

X_tr, y_tr = ring(100)
X_te, y_te = ring(1000)
raw = lambda X: np.column_stack([np.ones(len(X)), X])
better = lambda X: np.column_stack([np.ones(len(X)), X, (X ** 2).sum(axis=1)])
for name, f in (("x, y", raw), ("x, y, r²", better)):
    w = fit_logistic(f(X_tr), y_tr)
    print(f"{name:9} train {np.mean((f(X_tr) @ w > 0) == y_tr):.2f}  test {np.mean((f(X_te) @ w > 0) == y_te):.2f}")
```

```output
x, y      train 0.40  test 0.33
x, y, r²  train 1.00  test 1.00
```

```bench
id: feature-lab
title: Make the pattern visible
fallback: Add squared and product features to a linear classifier and watch its boundary.
```

## Reading the ring

With x and y alone accuracy is 0.33 to 0.40, worse than guessing because the best line cannot separate inside from outside. Adding one column, the squared distance from the centre, gives 1.00. The model did not get stronger; the question got easier.

## Where good features come from

Ask what an expert would compute: price **per** square metre, **days since** last purchase, **ratio** of debt to income, counts over a recent window.

## Costs

Every feature must be computed the same way in production as in training, and each extra one is a chance to overfit ([[Feature Selection]]). Deep networks learn features from raw pixels and text, but tables still reward hand-made ones.

## Practise

<details><summary>Which feature helps a linear model on y = x₁ × x₂?</summary>
The product itself.
</details>

## Key terms

* **Derived feature:** computed from other columns.
