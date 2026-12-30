**Boosting** builds a model one small tree at a time, each correcting what the sum so far gets wrong (Jerome Friedman, 2001).

**You need:** [[Random Forests]], [[The Learning Loop]] and [[Gradient Descent]].

## Gradient descent on predictions

Start with a constant F₀. Each round:

1. compute the negative gradient of the loss at the current predictions,
2. fit a small tree h to it,
3. update F ← F + η h.

For squared error the negative gradient is simply the **residual** y − F.

![Predictions built by adding small trees: a constant, then a first correction, then a second.](_figures/boost.svg)

## From scratch

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n):
    x = rng.uniform(0, 10, n)
    return x, np.sin(x) + 0.1 * x + rng.normal(0, 0.3, n)
(x, y), (xt, yt) = data(100), data(2000)

def stump(x, r):
    best = None
    for cut in np.unique(x)[:-1]:
        a, b = r[x <= cut].mean(), r[x > cut].mean()
        error = np.sum((r - np.where(x <= cut, a, b)) ** 2)
        if best is None or error < best[0]:
            best = (error, cut, a, b)
    return best[1:]

for rate in (1.0, 0.1):
    F, Ft = np.full(100, y.mean()), np.full(2000, y.mean())
    for m in range(1, 1001):
        cut, a, b = stump(x, y - F)
        F = F + rate * np.where(x <= cut, a, b)
        Ft = Ft + rate * np.where(xt <= cut, a, b)
        if m in (1, 10, 100, 1000):
            print(f"rate {rate}  rounds {m:4}  train {np.mean((y - F) ** 2):.3f}  test {np.mean((yt - Ft) ** 2):.3f}")
```

```output
rate 1.0  rounds    1  train 0.274  test 0.357
rate 1.0  rounds   10  train 0.074  test 0.142
rate 1.0  rounds  100  train 0.037  test 0.125
rate 1.0  rounds 1000  train 0.009  test 0.156
rate 0.1  rounds    1  train 0.437  test 0.551
rate 0.1  rounds   10  train 0.295  test 0.396
rate 0.1  rounds  100  train 0.101  test 0.177
rate 0.1  rounds 1000  train 0.041  test 0.118
```

Training error keeps falling; test error turns back up. Unlike a forest, boosting **can** overfit by running too long, so stop on validation error. Small steps with more rounds usually do better.

```bench
id: gradient-boosting
title: Fix the mistakes, one tree at a time
fallback: Add boosting rounds and watch the fitted curve follow the data.
```

## Reading the two rates

At rate 1.0 test error is lowest near 100 rounds (0.125) and rises by 1,000. At rate 0.1 it is still falling at 1,000 and reaches 0.118. Smaller steps go further before overfitting.

## Three rounds by hand

Five points, stumps, and a rate of 0.5:

```python
x5 = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
y5 = np.array([1.0, 1.2, 3.0, 3.2, 3.1])
F = np.full(5, y5.mean())
print("start   ", np.round(F, 2))
for m in (1, 2, 3):
    residual = y5 - F
    cut, a, b = stump(x5, residual)
    F = F + 0.5 * np.where(x5 <= cut, a, b)
    print(f"round {m}: residuals {np.round(residual, 2)}  split at {cut:.0f}, adds {0.5 * a:+.2f} / {0.5 * b:+.2f}")
    print("         prediction", np.round(F, 2))
```

```output
start    [2.3 2.3 2.3 2.3 2.3]
round 1: residuals [-1.3 -1.1  0.7  0.9  0.8]  split at 2, adds -0.60 / +0.40
         prediction [1.7 1.7 2.7 2.7 2.7]
round 2: residuals [-0.7 -0.5  0.3  0.5  0.4]  split at 2, adds -0.30 / +0.20
         prediction [1.4 1.4 2.9 2.9 2.9]
round 3: residuals [-0.4 -0.2  0.1  0.3  0.2]  split at 2, adds -0.15 / +0.10
         prediction [1.25 1.25 3.   3.   3.  ]
```

The first stump separates the two low values from the three high ones and closes half of the gap. The second round finds what is left of the same gap and halves it again. With a rate of 0.5, each round removes only part of the error it sees, leaving room for later trees to disagree.

## Against forests

| | Random forest | Boosting |
| --- | --- | --- |
| trees | deep, independent | shallow, sequential |
| reduces | variance | bias, then adds variance |
| tuning | little | rate, rounds, depth |

The libraries used in practice add much more: [[Boosting in Practice]].

## Practise

<details><summary>What does the next tree fit, under squared error?</summary>
The current residuals.
</details>

## Key terms

* **Shrinkage:** scaling each tree by a small rate.
* **Weak learner:** a simple model used as a building block.
