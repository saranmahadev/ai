A **decision tree** predicts by asking a chain of questions about the features, such as "income above 50,000?", until it reaches a leaf.

**You need:** [[Trees and Hierarchies]], [[Datasets, Features and Labels]] and [[Train, Validation and Test Sets]].

![A small tree: a question at the top, a second question on one side, and three leaves.](_figures/tree.svg)

## How one is grown

Try every feature and every threshold, keep the question that separates the classes best, and repeat on each side. This is **greedy**: each question is chosen without looking ahead. Finding the smallest best tree is computationally hard.

## A tree from scratch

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

for depth in (1, 3, 5, 20):
    tree = grow(X, y, depth)
    print(f"depth {depth:2}  train {accuracy(tree, X, y):.2f}  test {accuracy(tree, T, t):.2f}")
```

```output
depth  1  train 0.59  test 0.52
depth  3  train 0.78  test 0.71
depth  5  train 0.86  test 0.74
depth 20  train 1.00  test 0.70
```

The boundary is a circle, which a tree must build from rectangles. Deep trees then start fitting the wrong labels.

```bench
id: decision-tree-regions
title: Rectangles that decide
fallback: Grow a tree deeper and watch it carve the plane into rectangles.
```

## Reading the depths

Training accuracy climbs to 1.00 at depth 20 while test accuracy peaks at 0.74 around depth 5 and falls to 0.70. The extra depth is spent carving boxes around individual mislabelled points.



## How stable is the tree?

Grow the same depth-3 tree on six random halves of the data:

```python
for seed in range(1, 7):
    keep = np.random.default_rng(seed).choice(300, 150, replace=False)     # a random half of the rows
    tree = grow(X[keep], y[keep], 3)
    print(f"sample {seed}: first question  x{tree[0]} <= {tree[1]:.2f}   test {accuracy(tree, T, t):.2f}")
```

```output
sample 1: first question  x1 <= 0.82   test 0.69
sample 2: first question  x0 <= 0.82   test 0.73
sample 3: first question  x0 <= 0.86   test 0.68
sample 4: first question  x1 <= 0.26   test 0.72
sample 5: first question  x0 <= 0.82   test 0.71
sample 6: first question  x0 <= 0.82   test 0.72
```

Most halves open with a cut near 0.82 on one of the two features, but which feature changes, and one sample asks something quite different. Everything below the first question depends on it, so the trees differ throughout even where their accuracy is similar. Do not read much into which feature a single tree chose. Averaging many such unstable trees is what [[Random Forests]] do.

## Strengths and limits

Readable, needs no scaling, handles mixed kinds of feature and finds interactions. But a small change in the data can change the whole tree, diagonal boundaries need many steps, and a regression tree cannot predict beyond the values it has seen.

Regression trees work the same way, choosing splits that reduce squared error and predicting the leaf average. The best known algorithm family is **CART** (Breiman and others, 1984).

## Practise

<details><summary>Does a tree change if a feature is multiplied by 1000?</summary>
No: the thresholds scale with it.
</details>

## Key terms

* **Leaf:** a node that gives a prediction.
* **Greedy:** taking the best step now without looking ahead.
