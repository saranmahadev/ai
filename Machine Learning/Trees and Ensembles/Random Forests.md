One deep tree is accurate on average and unstable. A **random forest** ([Leo Breiman, 2001](https://doi.org/10.1023/A:1010933404324)) grows many different trees and lets them vote.

**You need:** [[Pruning and Overfitting]], [[Law of Large Numbers]] and [[Variance and Standard Deviation]].

## Two sources of difference

1. **Bagging:** each tree sees a **bootstrap** sample, drawn with replacement.
2. **Random features:** each split may only choose among a random subset.

## The committee picture

A hundred people who all read the same newspaper make the same mistakes, and their vote adds little. Members with different information make different mistakes, which cancel. Both sources of randomness exist to make the trees disagree.

## Why averaging helps, and how far

For B trees, each with variance σ², and correlation ρ between pairs:

$$\mathrm{Var} = \rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$$

More trees remove the second term, never the first. Random features lower ρ.

```python
for rho in (0.0, 0.3):
    print(rho, [round(rho + (1 - rho) / B, 3) for B in (1, 10, 100, 1000)])
```

```output
0.0 [1.0, 0.1, 0.01, 0.001]
0.3 [1.0, 0.37, 0.307, 0.301]
```

## A forest from scratch

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n):
    X = rng.uniform(0, 1, (n, 2))
    y = ((X[:, 0] - 0.5) ** 2 + (X[:, 1] - 0.5) ** 2 < 0.12).astype(int)
    flip = rng.random(n) < 0.15                      # 15% of labels are wrong
    return X, np.where(flip, 1 - y, y)
(X, y), (T, t) = data(300), data(3000)

def gini(y):
    p = y.mean()
    return 2 * p * (1 - p)

def grow(X, y, depth, features=None):
    if depth == 0 or len(y) < 2 or y.min() == y.max():
        return y.mean()                              # a leaf: share of class 1
    best = None
    columns = range(X.shape[1]) if features is None else rng.choice(X.shape[1], features, replace=False)
    for j in columns:
        for cut in np.unique(X[:, j])[:-1]:
            left = X[:, j] <= cut
            score = left.mean() * gini(y[left]) + (1 - left.mean()) * gini(y[~left])
            if best is None or score < best[0]:
                best = (score, j, cut, left)
    if best is None:
        return y.mean()
    _, j, cut, left = best
    return (j, cut, grow(X[left], y[left], depth - 1, features), grow(X[~left], y[~left], depth - 1, features))

def predict(tree, x):
    while isinstance(tree, tuple):
        tree = tree[2] if x[tree[0]] <= tree[1] else tree[3]
    return tree

def accuracy(tree, X, y):
    return np.mean([(predict(tree, x) > 0.5) == label for x, label in zip(X, y)])

n = len(y)
trees, chosen = [], []
for _ in range(60):
    rows = rng.integers(0, n, n)                     # bootstrap
    trees.append(grow(X[rows], y[rows], 20, features=1))
    chosen.append(np.zeros(n, bool)); chosen[-1][rows] = True

votes = np.array([[predict(tree, x) > 0.5 for x in T[:1000]] for tree in trees])
for B in (1, 5, 20, 60):
    print(f"{B:2} trees  test {np.mean((votes[:B].mean(axis=0) > 0.5) == t[:1000]):.3f}")

share = sum(chosen) / len(chosen)
print("average share of rows each tree sees:", round(float(share.mean()), 2))
```

```output
 1 trees  test 0.660
 5 trees  test 0.764
20 trees  test 0.781
60 trees  test 0.800
average share of rows each tree sees: 0.63
```

## Reading the forest

One tree scores 0.660, five 0.764, twenty 0.781 and sixty 0.800. Most of the gain comes early, as the formula predicts: the term that shrinks with more trees is soon small and only the shared part is left.

## Out-of-bag error

Each tree misses about 37% of the rows (1 − 1/e of them are drawn). Test each row using only the trees that never saw it: an error estimate with no separate validation set.

```python
oob = []
for i in range(n):
    v = [predict(tree, X[i]) > 0.5 for tree, c in zip(trees, chosen) if not c[i]]
    oob.append((np.mean(v) > 0.5) == y[i])
print("out-of-bag accuracy", round(float(np.mean(oob)), 3))
```

```output
out-of-bag accuracy 0.787
```

```bench
id: random-forest
title: Many trees, one vote
fallback: Add trees and watch the jagged boundary smooth out.
```

## Feature importance

Shuffle one column and see how much accuracy drops (**permutation importance**). Correlated features share the credit, and importance is not cause.

## Practise

<details><summary>Can adding trees cause overfitting?</summary>
Not in the usual sense: the average settles down. The depth of the trees matters more.
</details>

## Key terms

* **Bagging:** averaging models fitted to bootstrap samples.
