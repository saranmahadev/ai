The **rank** of a matrix is the number of independent directions in its output. Its **null space** is the set of inputs it sends to zero. Together they say what a transformation keeps and what it throws away.

**You need:** [[Linear Independence and Basis]], [[Matrices as Transformations]] and [[Determinant]].

## Keep and discard

[[1, 2], [2, 4]] sends the whole plane onto a single line: rank 1. Every multiple of (2, −1) goes to zero: that is its null space.

rank + dimension of the null space = number of columns

This is the **rank–nullity** theorem. Also, the number of independent columns always equals the number of independent rows.

```python
import numpy as np
M = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
rank = int(np.linalg.matrix_rank(M))
print("rank", rank, "nullity", M.shape[1] - rank)
print(M @ np.array([1, -2, 1]))
```

```output
rank 2 nullity 1
[0 0 0]
```

The third row is twice the second minus the first, so there are only two independent directions.

## A flat shadow

A shadow keeps width and height and loses depth. Rank is how many directions survive, the null space is the directions that vanish. Objects differing only in depth cast the same shadow.

## What the null space means

If Az = 0, then A(x + z) = Ax. No observation of the output can tell x from x + z. In a linear model with redundant features, many weight vectors give identical predictions.

```python
X = np.array([[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]])     # second feature = 2 x first
for w in ([3, 0], [1, 1], [-1, 2]):
    print(w, X @ np.array(w))
```

```output
[3, 0] [3. 6. 9.]
[1, 1] [3. 6. 9.]
[-1, 2] [3. 6. 9.]
```

## Low rank as compression

A matrix of rank r can be written as a product of an (m × r) and an (r × n) matrix, needing r(m + n) numbers in place of mn.

```python
m, n, r = 10_000, 10_000, 50
print(f"{m * n:,} vs {r * (m + n):,}")
```

```output
100,000,000 vs 1,000,000
```

[[Low-Rank Approximation and Matrix Factorisation]] uses this.

## Real data has noise

Measured data is almost never exactly low rank. One looks at the singular values and asks how many are large ([[SVD and PCA]]).

## Practise

<details><summary>A 5 × 8 matrix has rank 5. What is the dimension of its null space?</summary>
3.
</details>

## Key terms

* **Rank:** the dimension of the output.
* **Null space:** inputs mapped to zero.
