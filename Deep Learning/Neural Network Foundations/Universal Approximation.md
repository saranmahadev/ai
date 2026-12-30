With one hidden layer and enough units, a network can approximate **any continuous function** on a bounded region as closely as you like.

**You need:** [[The Multilayer Feedforward Network]] and [[Continuity]].

## The intuition

Two shifted sigmoids subtracted make a **bump**. Enough bumps of the right heights trace any curve.

```python
import numpy as np
x = np.linspace(0, 1, 500)
target = np.sin(2 * np.pi * x) + 0.5 * np.sin(5 * np.pi * x)
sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -50, 50)))

for bumps in (5, 20, 80):
    edges = np.linspace(0, 1, bumps + 1)
    fit = np.zeros_like(x)
    for a, b in zip(edges, edges[1:]):
        height = np.sin(2 * np.pi * (a + b) / 2) + 0.5 * np.sin(5 * np.pi * (a + b) / 2)
        left = sig(1000 * (x - a)) if a > 0 else 1.0
        right = sig(1000 * (x - b)) if b < 1 else 0.0
        fit += height * (left - right)
    print(f"{bumps:2} bumps: worst error {np.max(np.abs(fit - target)):.3f}")
```

```output
 5 bumps: worst error 1.088
20 bumps: worst error 0.348
80 bumps: worst error 0.088
```

```bench
id: universal-bumps
title: Build a curve from bumps
fallback: Add hidden units and watch the approximation tighten.
```

## Reading the errors

Going from 5 to 20 to 80 bumps lowers the worst error from 1.088 to 0.348 to 0.088: more units, closer fit. Here the bumps were placed and sized by hand-written rules. The theorem promises that good weights **exist**, which is a different matter from finding them.

## What the theorem does not say

* how many units are needed (it can be astronomically many),
* that gradient descent will **find** the weights,
* that the result will generalise,
* anything outside the region.

Shown for sigmoid-like units by Cybenko (1989) and Hornik and others (1989), and for any non-polynomial activation by Leshno and others (1993).

## Practise

<details><summary>Does it guarantee good predictions on new data?</summary>
No: it concerns what can be represented, not what is learned.
</details>

## Key terms

* **Expressiveness:** the range of functions a model can represent.
