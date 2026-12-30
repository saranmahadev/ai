A tree grown until every leaf is pure has memorised the data, mistakes and all. **Pruning** keeps it smaller.

**You need:** [[Decision Trees]], [[Impurity and Splits]] and [[Overfitting in Statistics]].

## Stop early or cut back

* **Pre-pruning:** limit depth, require a minimum leaf size, demand a minimum gain.
* **Post-pruning:** grow fully, then remove branches that do not pay. **Cost-complexity pruning** minimises error + α × (number of leaves).

Stopping early can miss a split that only pays off one level later, as in XOR. Pruning afterwards can see it.

## A rule too detailed to be true

"Customers aged 34 with 3 orders on a Tuesday cancel" may describe one person in the data. Pruning removes rules that too few examples support.

## What the two rows show

The full tree has 71 leaves, perfect training accuracy and 0.70 on test. Pruned to 15 leaves it gets only 0.87 on training and 0.79 on test. Giving up fit to the training data bought nine points where it counts.

## Post-pruning with validation data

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

(V, v) = data(300)

def leaves(tree):
    return 1 if not isinstance(tree, tuple) else leaves(tree[2]) + leaves(tree[3])

def prune(tree, X, y, V, v):
    if not isinstance(tree, tuple):
        return tree
    j, cut, left, right = tree
    a, b = X[:, j] <= cut, V[:, j] <= cut
    tree = (j, cut, prune(left, X[a], y[a], V[b], v[b]), prune(right, X[~a], y[~a], V[~b], v[~b]))
    leaf = y.mean()
    kept = sum((predict(tree, x) > 0.5) == label for x, label in zip(V, v))
    cut_off = sum((leaf > 0.5) == label for label in v)
    return leaf if cut_off >= kept else tree

full = grow(X, y, 20)
small = prune(full, X, y, V, v)
for name, tree in (("full", full), ("pruned", small)):
    print(f"{name:7} leaves {leaves(tree):3}  train {accuracy(tree, X, y):.2f}  test {accuracy(tree, T, t):.2f}")
```

```output
full    leaves  71  train 1.00  test 0.70
pruned  leaves  15  train 0.87  test 0.79
```

```bench
id: pruning-overfitting
title: How deep is too deep?
fallback: Change depth and leaf size and compare training and validation accuracy.
```

## Practise

<details><summary>Training accuracy 100%, test 70%. What first?</summary>
Limit depth or leaf size, or prune.
</details>

## Key terms

* **Pruning:** removing or preventing branches.
