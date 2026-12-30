The **multivariate Gaussian** is the normal curve for vectors. A mean vector places it and a **covariance matrix** gives its spread and tilt. It is the default model of continuous noise in machine learning.

**You need:** [[Joint and Marginal Distributions]], [[Continuous Distributions]] and [[Positive Definite Matrices and Quadratic Forms]].

## The density

For a vector x of length d:

$$f(x) = \frac{1}{\sqrt{(2\pi)^d \det\Sigma}}\; \exp\!\left(-\tfrac12 (x-\mu)^{\mathsf T} \Sigma^{-1} (x-\mu)\right)$$

Σ holds the variances on its diagonal and covariances elsewhere. It is symmetric and positive semi-definite (the formula needs it to be positive definite), because the variance of any combination aᵀx is aᵀΣa and cannot be negative.

## Its shape

![Three clouds of contour ellipses: a circle for equal independent variances, an axis-aligned ellipse for unequal variances, and a tilted ellipse for correlated variables.](_figures/ellipses.svg)

Points of equal density form ellipsoids. Their axes are the **eigenvectors** of Σ, and their half-lengths grow with the square roots of the eigenvalues: the geometry of [[Principal Component Analysis]].

The exponent's quadratic form is the squared **Mahalanobis distance**: distance measured in standard deviations along each axis.

```python
import numpy as np
S = np.array([[4.0, 1.8], [1.8, 1.0]])
values, vectors = np.linalg.eigh(S)
print(np.round(values, 4))
inv = np.linalg.inv(S)
for x in (np.array([2.0, 0.9]), np.array([0.9, -2.0])):
    print(x, "length", round(float(np.linalg.norm(x)), 3), "Mahalanobis", round(float(np.sqrt(x @ inv @ x)), 3))
```

```output
[0.1569 4.8431]
[2.  0.9] length 2.193 Mahalanobis 1.0
[ 0.9 -2. ] length 2.193 Mahalanobis 5.536
```

Both points are about as far from the centre, but the second goes against the correlation and is far more surprising.

## Surprise is not the same as distance

Height and weight rise together. A tall heavy person lies along the long axis of the cloud, a tall light one across it. Both may be equally far from average, and only the second is surprising.

## Sampling it

If z holds independent standard normals and Σ = LLᵀ (a **Cholesky** factor), then x = μ + Lz has covariance LE[zzᵀ]Lᵀ = Σ.

```python
rng = np.random.default_rng(0)
L = np.linalg.cholesky(S)
X = rng.normal(size=(200_000, 2)) @ L.T + np.array([1.0, -1.0])
print(np.round(X.mean(axis=0), 2))
print(np.round(np.cov(X.T), 2))
```

```output
[ 1. -1.]
[[4.01 1.8 ]
 [1.8  1.  ]]
```

## Three convenient facts

* Any linear transformation of a Gaussian is Gaussian: Ax + b has mean Aμ + b and covariance AΣAᵀ.
* Marginals are Gaussian: keep the matching entries of μ and Σ.
* Conditionals are Gaussian too. In two dimensions, x1 given x2 has mean μ1 + (σ12/σ22)(x2 − μ2) and variance σ11 − σ12²/σ22. Here σ11 and σ22 are variances.

```python
keep = np.abs(X[:, 1] - 0.0) < 0.02                  # x2 close to 0, one above its mean
print(round(float(X[keep, 0].mean()), 2), "predicted", 1 + 1.8 / 1.0 * 1.0)
print(round(float(X[keep, 0].var()), 2), "predicted", round(4 - 1.8 ** 2 / 1.0, 2))
```

```output
2.79 predicted 2.8
0.77 predicted 0.76
```

Observing x2 moved the mean of x1 and shrank its variance. This is the core of Kalman filters and Gaussian processes.

## A caution

Zero covariance implies independence **for jointly Gaussian variables**, not in general. And in high dimensions almost all of the probability lies in a thin shell at distance about √d from the mean, not near the peak.

```python
for d in (1, 10, 1000):
    r = np.linalg.norm(rng.normal(size=(5000, d)), axis=1)
    print(d, round(float(r.mean()), 2), round(float(r.std()), 2))
```

```output
1 0.8 0.6
10 3.08 0.71
1000 31.6 0.71
```

## Where it appears

Diffusion models add Gaussian noise in steps; variational autoencoders use a Gaussian latent space; anomaly detectors flag large Mahalanobis distances.

## Practise

<details><summary>What does a diagonal Σ say about the components?</summary>
They are uncorrelated, and for a joint Gaussian therefore independent.
</details>

## Key terms

* **Covariance matrix:** variances and covariances of a vector.
* **Mahalanobis distance:** distance scaled by the covariance.
