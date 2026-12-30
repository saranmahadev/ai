The **learning rate** decides how far each step goes. It is usually the first setting to tune.

**You need:** [[Gradient Descent]] and [[Higher Derivatives and Curvature]].

## Three regimes

![Three loss curves: a small rate falls slowly, a good rate falls quickly and levels off, and too large a rate grows without limit.](_figures/rates.svg)

The curves above come from this code.

```python
import numpy as np
rng = np.random.default_rng(0)
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])     # two features on very different scales
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)

def loss(w): return float(np.mean((X @ w - y) ** 2))
def grad(w, idx=slice(None)): return 2 * X[idx].T @ (X[idx] @ w - y[idx]) / len(y[idx])

for rate in (0.01, 0.1, 0.118):
    w = np.zeros(2)
    history = []
    for step in range(60):
        history.append(loss(w))
        w -= rate * grad(w)
    print(f"rate {rate:5}  loss at 0, 10, 59: {history[0]:.3f}  {history[10]:.3f}  {history[59]:.3g}")
```

```output
rate  0.01  loss at 0, 10, 59: 9.391  1.092  0.558
rate   0.1  loss at 0, 10, 59: 9.391  0.385  0.012
rate 0.118  loss at 0, 10, 59: 9.391  25.994  6.21e+03
```

```bench
id: lr-race
title: Too small, just right, too big
fallback: Race several learning rates on one curve and see which crawl, converge or diverge.
```

## Reading the three rates

At 0.01 the loss is still 0.558 after 59 steps; at 0.1 it is 0.012. At 0.118, only slightly larger, it reaches 6,210. The useful range can end abruptly, so raise the rate with care.

## Finding one

Try values a factor of 3 or 10 apart on a log scale. A common method is to raise the rate steadily over a short run and pick a value somewhat below where the loss blows up.

## Schedules

One rate need not serve the whole run.

```python
import math
def schedule(t, total=1000, warmup=100, peak=1.0):
    if t < warmup:
        return peak * (t + 1) / warmup
    return 0.5 * peak * (1 + math.cos(math.pi * (t - warmup) / (total - warmup)))

print([round(schedule(t), 3) for t in (0, 50, 100, 550, 999)])
```

```output
[0.01, 0.51, 1.0, 0.5, 0.0]
```

**Warm-up** avoids wild early steps; **decay** lets the model settle. See [[Deep Learning]].

## Practise

<details><summary>The loss falls smoothly but very slowly. What would you try?</summary>
A rate several times larger.
</details>

## Key terms

* **Learning rate:** the step-size multiplier.
* **Schedule:** how the rate changes during training.
