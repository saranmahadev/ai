To work out 391 × 17 it helps to see that 391 = 17 × 23. Matrices can be split into factors as well. Two of these splits do most of the quiet work inside statistics and machine learning libraries.

**You need:** [[Orthogonality and Projection]], [[Least Squares]] and [[Positive Definite Matrices and Quadratic Forms]].

## Why triangles are good

Here is a system you can solve in your head, from the bottom upwards:

2x + y = 7 and 3y = 9

The second line gives y = 3, and then the first gives x = 2. A matrix with zeros below the diagonal always works like that. So the aim is to turn any problem into a **triangular** one.

## QR: straighten the columns

Any matrix A with independent columns can be written as

$$A = QR$$

Q has columns of length 1, at right angles to each other. R is triangular and records how to mix them back into A. Take the columns of A one by one, and remove from each what the earlier ones already contain ([[Orthogonality and Projection]]).

What is it good for? Least squares. The usual equations AᵀAx = Aᵀb become, since QᵀQ is the identity:

$$Rx = Q^{\mathsf T} b$$

It is triangular, so you can just read the answer off from the bottom up. But the real gain is **accuracy**. Forming AᵀA squares the condition number, and squares your trouble with it:

```python
import numpy as np
x = np.linspace(0, 1, 50)
A = np.vander(x, 12, increasing=True)              # a curve with 12 terms: columns that nearly repeat each other
truth = np.ones(12)
b = A @ truth

Q, R = np.linalg.qr(A)
by_qr = np.linalg.solve(R, Q.T @ b)
by_normal = np.linalg.solve(A.T @ A, A.T @ b)
print("largest error with QR:             ", "below 0.000001" if abs(by_qr - truth).max() < 1e-6 else "large")
print("largest error with AᵀA:            ", "below 0.000001" if abs(by_normal - truth).max() < 1e-6 else "above 0.000001")
print("how many times larger, at least 1000:", abs(by_normal - truth).max() > 1000 * abs(by_qr - truth).max())
```

```output
largest error with QR:              below 0.000001
largest error with AᵀA:             above 0.000001
how many times larger, at least 1000: True
```

Same data, same question, and the second way loses thousands of times more precision. That's why a library never forms AᵀA unless you force it to.

## Cholesky: the square root of a matrix

A positive number has a square root. A symmetric, **positive definite** matrix has something like it, a triangular L with

$$A = LL^{\mathsf T}$$

It takes half the work of ordinary elimination, and has three common uses.

**Correlated random numbers.** Draw independent ones, multiply by L, and they get exactly the covariances you wanted:

```python
C = np.array([[1.0, 0.8], [0.8, 1.0]])
L = np.linalg.cholesky(C)
print(L)
z = np.random.default_rng(0).normal(size=(2, 200_000))
print(np.cov(L @ z).round(2))
```

```output
[[1.  0. ]
 [0.8 0.6]]
[[1.  0.8]
 [0.8 1. ]]
```

Read L row by row. The first number is taken as it comes. The second is 0.8 of the first, and 0.6 of something new. That is what a correlation of 0.8 means.

**A cheap test.** The split exists only if the matrix is positive definite. Trying it is the quickest way to find out.

```python
try:
    np.linalg.cholesky(np.array([[1.0, 1.2], [1.2, 1.0]]))
except np.linalg.LinAlgError as e:
    print("not a covariance matrix:", e)
```

```output
not a covariance matrix: Matrix is not positive definite
```

A correlation of 1.2 cannot exist, and the matrix gives itself away.

**Determinants.** The determinant of A is the product of the diagonal of L, squared. Its logarithm is then a plain sum, which the [[Multivariate Gaussian]] needs.

## Which one when

| You have | Use |
| --- | --- |
| square A, solve Ax = b | LU, which is elimination written as a split. `np.linalg.solve` does it |
| symmetric, positive definite A | Cholesky: twice as fast |
| more rows than columns, best fit | QR |
| columns that nearly repeat, or you don't know the rank | [[SVD and PCA|SVD]]: slower, and the safest |

If you have many right-hand sides b with the same A, split **once** and reuse it. The splitting is the expensive part.

## When it breaks

Covariance matrices measured from data can miss being positive definite by a hair, through rounding or too few examples. Cholesky then fails. The usual cure is to add a tiny number such as 0.000001 to the diagonal. If it needs more than that, the matrix has a real problem, and you should find out what it is.

## Practise

<details><summary>Why is solving with a triangular matrix so quick?</summary>
Each row brings only one new unknown. For n unknowns it takes about n²/2 multiplications, in place of about n³/3 for elimination.
</details>

<details><summary>You want random numbers with standard deviations 2 and 3, and correlation 0. What is L?</summary>
The diagonal matrix with 2 and 3.
</details>

## Key terms

* **Triangular matrix:** one with only zeros below (or above) the diagonal.
* **QR:** A as a matrix with perpendicular unit columns times a triangular one.
* **Cholesky factor:** the triangular L with LLᵀ = A, for a positive definite A.
