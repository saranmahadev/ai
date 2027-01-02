**PCA** finds the directions along which data varies most. Keeping only the first few gives a shorter description of each point that loses as little as possible.

**You need:** [[SVD and PCA]].

## The steps

1. **Centre**: subtract the mean of each feature.
2. Take the SVD of the data matrix (rows are points).
3. The rows of Vᵀ are the **principal directions**. The variance along each is σ²/(n − 1).
4. Project the points onto the first k.

The same directions are the eigenvectors of the covariance matrix XᵀX/(n − 1).

```python
import numpy as np
X = np.array([[-2, -1], [-1, -1], [0, 0], [1, 1], [2, 1]], dtype=float)
X = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(X, full_matrices=False)

variance = s ** 2 / (len(X) - 1)
first = Vt[0] * np.sign(Vt[0, 0])
print("variance:", np.round(variance, 3))
print("share of first:", f"{variance[0] / variance.sum():.1%}")
print("direction:", np.round(first, 3))
print("one number per point:", np.round(X @ first, 2))
```

```output
variance: [3.427 0.073]
share of first: 97.9%
direction: [0.851 0.526]
one number per point: [-2.23 -1.38  0.    1.38  2.23]
```

Why this direction: the variance of the projected points along a unit vector w is wᵀCw, and that is largest when w is the top eigenvector of the covariance C.

## The photograph angle

To photograph a flat fish you choose the side view, where it spreads out most, not head-on. PCA picks the viewing directions that keep the points most spread apart.

## Shape a cloud

```bench
id: pca-cloud
title: Principal axes of a point cloud
fallback: Sliders set the spread and tilt of a cloud of points and the bench draws its principal axes and the projection onto the first.
```

**Try this**

1. Make the two spreads equal. What happens to the first axis?
2. Turn on projection and compare a long thin cloud with a round one.

**What you should notice:** when the spreads are equal there is no preferred direction, and the "first component" is arbitrary.

## Scale matters

PCA follows variance, so units decide the answer.

```python
rng = np.random.default_rng(0)
height_m = rng.normal(1.7, 0.1, 500)
weight_g = 70_000 + 80_000 * (height_m - 1.7) + rng.normal(0, 8000, 500)
data = np.column_stack([height_m, weight_g])

for name, d in [("raw", data), ("standardised", (data - data.mean(0)) / data.std(0))]:
    _, _, Vt = np.linalg.svd(d - d.mean(0), full_matrices=False)
    print(f"{name:13}", np.round(np.abs(Vt[0]), 3))
```

```output
raw           [0. 1.]
standardised  [0.707 0.707]
```

Raw, weight in grams is everything. Standardised, both count.

## Where it comes from

The method is old: [Karl Pearson (1901)](https://doi.org/10.1080/14786440109462720) described it as finding the line or plane of closest fit to a cloud of points, and Harold Hotelling gave the form used today in 1933.

## Limits

* PCA sees only straight directions; data on a curve needs other methods.
* High variance is not the same as usefulness. The direction that separates two classes may have small variance.
* Components are mixtures of all features and may be hard to name.

## Practise

<details><summary>Data in 100 dimensions lies exactly on a plane. How many principal components have non-zero variance?</summary>
Two.
</details>

## Key terms

* **Principal component:** a direction of greatest remaining variance.
* **Explained variance:** the share of total variance a component holds.
