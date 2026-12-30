Each feature adds a dimension. Space grows so fast that data becomes sparse, and distances lose their contrast.

**You need:** [[Feature Engineering]], [[Geometry in Many Dimensions]] and [[Norms and Distance]].

## Cells

Split each axis into 10. In d dimensions there are 10ᵈ cells: 100 in 2D, ten billion in 10D. Data cannot fill them.

## Why everything becomes far

A point is close to another only if it is close in **every** coordinate. With a thousand coordinates, some will differ a lot by chance, for every pair. The differences average out and all pairs end up roughly equally far apart.

## Distances bunch

```python
import numpy as np
rng = np.random.default_rng(0)
for d in (2, 10, 100, 1000):
    points, query = rng.random((500, d)), rng.random(d)
    dist = np.linalg.norm(points - query, axis=1)
    print(f"d={d:4}  (farthest − nearest) / nearest = {(dist.max() - dist.min()) / dist.min():6.2f}")
```

```output
d=   2  (farthest − nearest) / nearest =  40.73
d=  10  (farthest − nearest) / nearest =   4.65
d= 100  (farthest − nearest) / nearest =   0.36
d=1000  (farthest − nearest) / nearest =   0.11
```

```bench
id: sparse-space
title: Far from everything
fallback: Raise the number of dimensions and watch nearest and farthest distances converge.
```

## Noise features hurt neighbours

One informative feature, then irrelevant ones added to it.

```python
def knn_accuracy(extra, n=200):
    def data(m):
        y = rng.integers(0, 2, m)
        signal = rng.normal(2 * y, 1)
        return np.column_stack([signal, rng.normal(0, 1, (m, extra))]), y
    (X, y), (T, t) = data(n), data(1000)
    d = ((T[:, None] - X[None]) ** 2).sum(axis=2)
    votes = y[np.argsort(d, axis=1)[:, :5]].mean(axis=1) > 0.5
    return np.mean(votes == t)

for extra in (0, 5, 50, 500):
    print(f"{extra:3} noise features: {knn_accuracy(extra):.2f}")
```

```output
  0 noise features: 0.81
  5 noise features: 0.79
 50 noise features: 0.69
500 noise features: 0.56
```

## Reading the neighbours

One useful feature gives 0.81. Adding 500 useless ones drops accuracy to 0.56, near a coin toss, although the useful feature is still there. Nearest neighbours cannot tell which columns to ignore.

## Why learning still works

Real data is not spread evenly. Images of faces occupy a thin, curved part of pixel space, of much lower dimension (the **manifold hypothesis**). Methods that find that structure, or reduce dimensions ([[Principal Component Analysis]]), escape much of the curse.

## Practise

<details><summary>Which suffers more: nearest neighbours or a linear model with few relevant inputs?</summary>
Nearest neighbours.
</details>

## Key terms

* **Sparsity:** points far apart relative to the space.
* **Manifold:** a low-dimensional surface the data lies near.
