The product AB is the single matrix that does B first and then A. Each entry is the dot product of a row of A with a column of B. Training and running neural networks is mostly this.

**You need:** [[Matrices as Transformations]] and [[Dot Product]].

## The rule

(AB)ᵢⱼ = row i of A · column j of B

The inner sizes must match: (m × n)(n × p) gives (m × p).

![Row 2 of the first matrix and column 1 of the second combine to give the entry in row 2, column 1 of the product.](_figures/matmul.svg)

```python
import numpy as np

def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]

A, B = [[1, 2], [3, 4]], [[0, 1], [1, 0]]
print(matmul(A, B), matmul(B, A))
print((np.array(A) @ B).tolist())
```

```output
[[2, 1], [4, 3]] [[3, 4], [1, 2]]
[[2, 1], [4, 3]]
```

AB swaps A's columns and BA swaps its rows. **Order matters.** Grouping does not: (AB)C = A(BC).

## Why order matters

Putting on socks and then shoes differs from shoes and then socks. Matrices are actions, and the product is one action after another, written right to left because the vector stands on the right.

## Four readings of one product

1. Each entry is a row-column dot product.
2. Each column of AB is A applied to a column of B.
3. Each row of AB is a combination of the rows of B.
4. AB is a sum of **outer products**, one for each column of A with the matching row of B.

```python
A, B = np.array([[1, 2], [3, 4], [5, 6]]), np.array([[1, 0, 2], [0, 1, 1]])
parts = [np.outer(A[:, k], B[k, :]) for k in range(2)]
print(np.array_equal(sum(parts), A @ B))
```

```output
True
```

The fourth reading explains low-rank methods: two thin matrices can only produce a product built from a few pieces.

## A batch at once

Stack 32 inputs as rows of X and multiply by weights W: all 32 outputs come out together. Graphics processors are built for exactly this.

```python
X, W = np.ones((32, 784)), np.ones((784, 10))
print((X @ W).shape, "multiplications:", 32 * 784 * 10)
```

```output
(32, 10) multiplications: 250880
```

## Grouping changes the cost

The answer is the same, the work is not. Multiplying (m × n)(n × p) takes mnp multiplications.

```python
m, n, p = 1000, 1000, 1          # A and B are 1000 x 1000, v has 1000 entries
print("(AB)v:", m * n * n + m * n * p, "  A(Bv):", n * n * p + m * n * p)
```

```output
(AB)v: 1001000000   A(Bv): 2000000
```

## Practise

<details><summary>Can a 3 × 4 matrix be multiplied by a 3 × 4 one?</summary>
No: the inner sizes 4 and 3 differ.
</details>

## Key terms

* **Matrix product:** the composition of two linear maps.
* **Outer product:** a column times a row, giving a whole matrix.
