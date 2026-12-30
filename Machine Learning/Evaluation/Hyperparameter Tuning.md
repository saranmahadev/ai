**Hyperparameters** are set before training: depth, penalty, learning rate. Tuning searches for good values within a budget.

**You need:** [[Cross-Validation]], [[Pruning and Overfitting]] and [[Learning Rate]].

## Grid or random?

Suppose only one of two hyperparameters matters much. Nine trials each way:

```python
import numpy as np
rng = np.random.default_rng(0)
def score(a, b):
    return 1 - (a - 0.63) ** 2 - 0.02 * (b - 0.5) ** 2

grid = [score(a, b) for a in (0.1, 0.5, 0.9) for b in (0.1, 0.5, 0.9)]
random = [max(score(*rng.random(2)) for _ in range(9)) for _ in range(10_000)]
print(f"grid best {max(grid):.4f}   random search, average best {np.mean(random):.4f}")
print("share of random runs that beat the grid:", np.mean(np.array(random) > max(grid)))
```

```output
grid best 0.9831   random search, average best 0.9940
share of random runs that beat the grid: 0.9217
```

A grid tries only three values of the important setting; random search tries nine (Bergstra and Bengio, 2012).

```bench
id: search-budget
title: Spend a search budget
fallback: Compare grid and random search with the same number of trials.
```

## Why random beats the grid here

Nine grid points give three values of each setting. If only one setting matters, six of the nine trials repeat information. Nine random points give nine different values of it.

## Better use of a budget

* Search rates and penalties on a **logarithmic** scale.
* **Successive halving:** train many briefly, keep the best half, repeat.
* **Bayesian optimisation:** model the score and choose where to look next ([[Gaussian Processes]]).

```python
true = rng.uniform(0.6, 0.9, 64)
alive, budget = np.arange(64), 100
while len(alive) > 1:
    seen = true[alive] + rng.normal(0, 0.5 / np.sqrt(budget), len(alive))
    alive, budget = alive[np.argsort(-seen)][: len(alive) // 2], budget * 2
print(f"chosen {true[alive[0]]:.3f}   best available {true.max():.3f}")
```

```output
chosen 0.898   best available 0.898
```

## Report honestly

Record how many trials you ran. Give the baseline the same effort as your new method.

## Practise

<details><summary>Why is a logarithmic scale used for learning rates?</summary>
Sensible values span several orders of magnitude.
</details>

## Key terms

* **Random search:** sampling settings at random.
