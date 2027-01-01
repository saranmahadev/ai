With two quantities, one number says whether they rise together. With fifty, there are 1,225 pairs. The **covariance matrix** keeps all of them in one table, and that table can answer questions about any mixture of the fifty.

**You need:** [[Joint and Marginal Distributions]], [[Variance and Standard Deviation]] and [[Matrix Multiplication]].

## The table

Row i, column j holds the covariance of quantity i with quantity j. On the diagonal each quantity meets itself, and the covariance of something with itself is its variance.

If X holds one example per row and every column has had its mean subtracted, the whole table is a single product:

$$C = \frac{1}{n-1} X^{\mathsf T} X$$

Each entry is the dot product of two columns. Large when they move together, negative when they oppose each other, near zero when they have nothing to do with each other.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 2000
size = rng.normal(100, 20, n)                         # flat size, m²
rooms = size / 25 + rng.normal(0, 0.5, n)             # more space, more rooms
distance = rng.normal(8, 3, n)                        # km to the centre, unrelated
rent = 9 * size - 40 * distance + rng.normal(0, 60, n)

X = np.column_stack([size, rooms, distance, rent])
X = X - X.mean(axis=0)
C = X.T @ X / (n - 1)
print("          size   rooms  distance   rent")
for name, row in zip(["size", "rooms", "distance", "rent"], C):
    print(f"{name:8}", "".join(f"{v:9.1f}" for v in row))
```

```output
          size   rooms  distance   rent
size         400.4     15.8     -0.4   3610.9
rooms         15.8      0.9     -0.0    144.4
distance      -0.4     -0.0      8.8   -352.8
rent        3610.9    144.4   -352.8  50144.4
```

## Reading the table

* It is **symmetric**: size with rooms is the same as rooms with size.
* Size and rent have a large positive entry. Distance and rent have a negative one: farther out is cheaper.
* Size and distance are near zero **compared with their spreads**. You cannot see that from the raw number, since every entry carries units: square metres times euros here, rooms times kilometres there.

Divide each entry by the two standard deviations, and the units disappear. That is the **correlation matrix**, with ones on its diagonal.

```python
s = np.sqrt(np.diag(C))
print((C / np.outer(s, s)).round(2))
```

```output
[[ 1.    0.85 -0.01  0.81]
 [ 0.85  1.   -0.02  0.69]
 [-0.01 -0.02  1.   -0.53]
 [ 0.81  0.69 -0.53  1.  ]]
```

## The spread of any mixture

Here is why the table is worth keeping. Take any weighted mixture of the quantities, with weights a. Its variance is

$$\mathrm{Var}(a^{\mathsf T} x) = a^{\mathsf T} C\, a$$

No new look at the data is needed. Suppose you mix two investments that each swing by 10:

```python
for rho in (1.0, 0.5, 0.0, -0.5):
    C2 = np.array([[100, 100 * rho], [100 * rho, 100]])
    a = np.array([0.5, 0.5])
    print(f"correlation {rho:4}: half of each swings by {np.sqrt(a @ C2 @ a):.1f}")
```

```output
correlation  1.0: half of each swings by 10.0
correlation  0.5: half of each swings by 8.7
correlation  0.0: half of each swings by 7.1
correlation -0.5: half of each swings by 5.0
```

Moving in step, the mixture is as shaky as its parts. Independent, it is calmer. Opposed, calmer still. Only the off-diagonal entry changed.

A variance can never be negative, so aᵀCa is at least zero for every a. In the language of [[Positive Definite Matrices and Quadratic Forms]], a covariance matrix is always **positive semidefinite**.

## Which directions vary most

Ask for the mixture with the greatest spread, and the answer is the eigenvector of C with the largest eigenvalue. That is [[Principal Component Analysis]]. Use C to shape a bell curve in many dimensions, and you have the [[Multivariate Gaussian]].

## Where it goes wrong

**Too few examples.** A table for 50 quantities has 1,275 different entries to estimate. With fewer examples than quantities it cannot even be inverted:

```python
for n in (20, 60, 5000):
    Z = rng.normal(size=(n, 50))                       # 50 quantities, truly unrelated, each of variance 1
    w = np.linalg.eigvalsh(np.cov(Z, rowvar=False))
    print(f"n={n:5}: smallest spread in any direction {max(w[0], 0):.2f}, largest {w[-1]:.2f}   (truth: 1 and 1)")
```

```output
n=   20: smallest spread in any direction 0.00, largest 5.57   (truth: 1 and 1)
n=   60: smallest spread in any direction 0.02, largest 3.50   (truth: 1 and 1)
n= 5000: smallest spread in any direction 0.83, largest 1.19   (truth: 1 and 1)
```

With 20 examples the table claims that some mixtures never vary at all, and that others vary far more than they do. A method that trusts the "certain" directions will be badly fooled. The usual remedy is **shrinkage**: blend the table with a plain diagonal one.

**Only straight-line links.** A zero means no linear relation, and not independence.

**Outliers.** Covariances are built from products, so a single wild row can dominate an entry.

## Practise

<details><summary>Two features have covariance 0 and variances 4 and 9. What is the variance of their sum?</summary>
13. With weights (1, 1), add all four entries of the table: 4 + 0 + 0 + 9.
</details>

<details><summary>You switch a column from metres to centimetres. What happens to the matrix?</summary>
Its row and column are multiplied by 100, and its variance, which lies in both, by 10,000. The correlation matrix does not change.
</details>

## Key terms

* **Covariance matrix:** the table of covariances of every pair of quantities, with variances on the diagonal.
* **Correlation matrix:** the same table after dividing by the standard deviations.
* **Shrinkage:** pulling an estimated matrix towards a simpler one to make it stable.
