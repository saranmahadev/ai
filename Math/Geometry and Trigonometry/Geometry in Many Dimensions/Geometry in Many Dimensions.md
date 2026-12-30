The formulas for distance work with any number of coordinates, but pictures from two or three dimensions mislead badly beyond them. Volume moves to the edges and random points end up almost equally far apart, a cluster of effects called the **curse of dimensionality**.

**You need:** [[Coordinates and Distance]] and [[Areas, Volumes and Scaling]].

## Everything is near the surface

Take a cube of side 1 and keep only the core that is at least 0.05 from every face. The core has side 0.9, so its volume is 0.9ⁿ.

```python
from math import pi, gamma
for n in (2, 10, 100):
    ball = pi ** (n / 2) / gamma(n / 2 + 1) / 2 ** n
    print(f"n={n:3}  core {0.9 ** n:.6f}   ball inside its cube {ball:.2e}")
```

```output
n=  2  core 0.810000   ball inside its cube 7.85e-01
n= 10  core 0.348678   ball inside its cube 2.49e-03
n=100  core 0.000027   ball inside its cube 1.87e-70
```

The second column shows the largest ball that fits in a cube. In 100 dimensions it fills almost none of it: the space is in the corners.

## One thin peel after another

In each direction, only 90% of the space is away from the faces. Demand that in a hundred directions at once and the chance is 0.9 multiplied by itself a hundred times, almost nothing.

## Distances bunch together

```bench
id: dimension-distances
title: Distances in many dimensions
fallback: A slider sets the number of dimensions; a histogram of distances between random points shows how narrow the spread becomes as dimensions grow.
```

**Try this**

1. Set 2 dimensions and note how wide the histogram is.
2. Go to 10, 100 and 500.
3. Compare the spread with the average at each setting.

**What you should notice:** the average grows, but the spread stays about the same size, so relative to the distances themselves it shrinks.

```python
import random
random.seed(1)

def contrast(n, points=200):
    query = [random.random() for _ in range(n)]
    ds = [sum((q - random.random()) ** 2 for q in query) ** 0.5 for _ in range(points)]
    return (max(ds) - min(ds)) / min(ds)

for n in (2, 10, 100, 1000):
    print(f"n={n:4}  (farthest - nearest) / nearest = {contrast(n):6.2f}")
```

```output
n=   2  (farthest - nearest) / nearest =  26.85
n=  10  (farthest - nearest) / nearest =   1.89
n= 100  (farthest - nearest) / nearest =   0.37
n=1000  (farthest - nearest) / nearest =   0.14
```

When the nearest and farthest points are nearly as far as each other, "nearest neighbour" says little (Beyer and others, 1999, give conditions under which this happens).

## Why learning still works

These results are for points whose coordinates are **independent random noise**. Real data is not like that. Pixels in a photo move together, and data tends to lie near a much lower-dimensional surface inside the big space. Models that learn good features exploit this. [[SVD and PCA]] is the simplest way to look for such structure.

## Sources

* Kevin Beyer, Jonathan Goldstein, Raghu Ramakrishnan and Uri Shaft, [When Is "Nearest Neighbor" Meaningful?](https://link.springer.com/chapter/10.1007/3-540-49257-7_15), 1999.

## Key terms

* **Curse of dimensionality:** problems that grow sharply with the number of dimensions.
* **Distance concentration:** distances becoming nearly equal in high dimensions.
