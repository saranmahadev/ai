A straight boundary in a richer feature space can be curved in the original one. A **kernel** gives the dot products of that richer space without ever building it.

**You need:** [[Support Vector Machines]], [[The SVM Dual]], [[Feature Engineering]] and [[Dot Product]].

## Lifting

Put red points on a line near zero and blue points on both sides of them. No single cut separates the colours. Now give each point a second number, its square. The line bends into a U, the blue points rise up its arms, and one straight cut divides them.

```bench
id: kernel-lift
title: Lift the data one dimension up
fallback: Add the feature x squared to points on a line and separate them with a single cut.
```

## The trick

Take two features and all products of degree two: φ(x) = (x₁², √2x₁x₂, x₂²). Then

$$\varphi(x)\cdot\varphi(z) = (x\cdot z)^2$$

```python
import numpy as np
phi = lambda v: np.array([v[0] ** 2, np.sqrt(2) * v[0] * v[1], v[1] ** 2])
x, z = np.array([1.0, 2.0]), np.array([3.0, -1.0])
print(round(float(phi(x) @ phi(z)), 6), float((x @ z) ** 2))
```

```output
1.0 1.0
```

One side builds the features; the other squares a number. With 1,000 inputs and degree 2 the features number about half a million, the kernel still one dot product.

## Common kernels

| Kernel | k(x, z) |
| --- | --- |
| linear | x·z |
| polynomial | (x·z + c)ᵈ |
| RBF (Gaussian) | exp(−γ‖x − z‖²) |

The RBF kernel's feature space is infinite-dimensional. A function is a valid kernel when its matrix of pairwise values is positive semi-definite.

## Similarity is enough

Many algorithms only ever ask "how alike are these two points?". A kernel answers that question as if the points had been lifted into a far richer space, so the same algorithm can draw curved boundaries.

## Kernel ridge on a ring

Any method written with dot products can be kernelised. Ridge regression becomes α = (K + λI)⁻¹y.

```python
rng = np.random.default_rng(0)
def ring(n, flip=0.0):
    y = rng.choice([-1.0, 1.0], n)
    r = np.where(y < 0, rng.uniform(0, 0.6, n), rng.uniform(0.9, 1.4, n))
    a = rng.uniform(0, 2 * np.pi, n)
    y = np.where(rng.random(n) < flip, -y, y)              # some labels are wrong
    return np.c_[r * np.cos(a), r * np.sin(a)], y
(X, y), (T, t) = ring(200, flip=0.15), ring(2000)

linear = lambda A, B: A @ B.T + 1
def rbf(g):
    return lambda A, B: np.exp(-g * ((A[:, None] - B[None]) ** 2).sum(axis=2))
for name, k, lam in (("linear", linear, 1), ("RBF gamma 1", rbf(1), 1), ("RBF gamma 500", rbf(500), 0.001)):
    alpha = np.linalg.solve(k(X, X) + lam * np.eye(200), y)
    print(f"{name:14} agrees with training labels {np.mean(np.sign(k(X, X) @ alpha) == y):.2f}   test {np.mean(np.sign(k(T, X) @ alpha) == t):.2f}")
```

```output
linear         agrees with training labels 0.41   test 0.34
RBF gamma 1    agrees with training labels 0.89   test 1.00
RBF gamma 500  agrees with training labels 1.00   test 0.87
```

A huge γ with little penalty makes each point similar mainly to itself. It reproduces every training label, the wrong ones included, and does worse on new points.

## Where it comes from

The idea of replacing dot products by a kernel inside a margin classifier was introduced by [Boser, Guyon and Vapnik (1992)](https://doi.org/10.1145/130385.130401), building on earlier work on potential functions.

## Cost

The matrix is n × n, and solving it costs n³. That limits kernel methods to moderate datasets.

## Practise

<details><summary>What does a large γ do to an RBF model?</summary>
It makes it very local and prone to overfitting.
</details>

## Key terms

* **Kernel trick:** computing feature-space dot products directly.
* **Gram matrix:** all pairwise kernel values.
