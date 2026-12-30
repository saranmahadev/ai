An **eigenvector** of a matrix is a direction it only stretches: Av = λv. The factor λ is the **eigenvalue**. They expose what a transformation does when applied again and again, and where data varies most.

**You need:** [[Matrices as Transformations]], [[Determinant]] and [[Polynomials and Quadratics]].

## Find them

```bench
id: eigen-finder
title: Find the directions that only stretch
fallback: Turn a test arrow and watch its image under a matrix; where the two line up, you have found an eigenvector.
```

**Try this**

1. Turn the arrow until input and output line up. Read the stretch.
2. Find the second such direction.
3. Try a rotation matrix. Can you find one?

## What is special about these directions

Most arrows are turned as well as stretched. A few are only stretched. Along those, the matrix behaves like a single number, and repeated application is just repeated multiplication by it.

## By algebra

Av = λv means (A − λI)v = 0 with v not zero, so A − λI must flatten something:

det(A − λI) = 0

For [[2, 1], [1, 2]] this is (2 − λ)² − 1 = 0, giving λ = 3 with v = (1, 1) and λ = 1 with v = (1, −1). Checks: the eigenvalues add to the **trace** (the sum of the diagonal, 4) and multiply to the determinant (3).

```python
import numpy as np
A = np.array([[2.0, 1.0], [1.0, 2.0]])
values, vectors = np.linalg.eigh(A)
print(values)
print(np.round(vectors, 4))
```

```output
[1. 3.]
[[-0.7071  0.7071]
 [ 0.7071  0.7071]]
```

A rotation by 90° turns every arrow, so it has no real eigenvector; its eigenvalues are complex numbers.

## Applying a matrix many times

Write a vector as a mix of eigenvectors. Each application multiplies each part by its own λ, so the largest |λ| comes to dominate. Repeating this and rescaling is **power iteration**.

```python
v = np.array([1.0, 0.0])
for step in range(1, 7):
    w = A @ v
    v = w / np.linalg.norm(w)
    print(step, np.round(v, 4), round(float(v @ A @ v), 4))
```

```output
1 [0.8944 0.4472] 2.8
2 [0.7809 0.6247] 2.9756
3 [0.7328 0.6805] 2.9973
4 [0.7158 0.6983] 2.9997
5 [0.71   0.7042] 3.0
6 [0.7081 0.7061] 3.0
```

The direction settles on (1, 1)/√2 and the value on 3. PageRank is computed by this kind of iteration.

The same fact explains instability: a signal passed repeatedly through a matrix grows if |λ| > 1 and fades if |λ| < 1, which troubles recurrent networks.

The same thing by parts: split the vector into eigenvector pieces, let each grow by its own λ, and add them up.

```python
mix = np.array([1.0, 0.0])                             # = half of (1, 1) plus half of (1, -1)
a, b = np.array([0.5, 0.5]), np.array([0.5, -0.5])
for n in (1, 2, 5):
    by_matrix = np.linalg.matrix_power(A, n) @ mix
    by_parts = 3 ** n * a + 1 ** n * b
    print(f"A applied {n} times: {by_matrix}   from the two parts: {by_parts}")
```

```output
A applied 1 times: [2. 1.]   from the two parts: [2. 1.]
A applied 2 times: [5. 4.]   from the two parts: [5. 4.]
A applied 5 times: [122. 121.]   from the two parts: [122. 121.]
```

The piece along (1, 1) is multiplied by 3 each time and the other stays put, so after a few steps the first is nearly all there is. Power iteration works **only** when one |λ| is strictly larger than the rest and the starting vector has some part along it. When two tie in size, it never settles:

```python
B = np.array([[0.0, 1.0], [1.0, 0.0]])               # swaps the two numbers: eigenvalues 1 and -1
v = np.array([1.0, 0.0])
for step in range(1, 5):
    v = B @ v
    print(step, v)
```

```output
1 [0. 1.]
2 [1. 0.]
3 [0. 1.]
4 [1. 0.]
```

## Symmetric matrices

A symmetric matrix always has real eigenvalues and a full set of orthogonal eigenvectors, so A = QΛQᵀ: rotate, stretch along the axes, rotate back.

```python
values, Q = np.linalg.eigh(A)
print(np.allclose(Q @ np.diag(values) @ Q.T, A))
```

```output
True
```

## Practise

<details><summary>What are the eigenvalues of a diagonal matrix?</summary>
Its diagonal entries, with the axes as eigenvectors.
</details>

<details><summary>If Av = 3v, what is A²v?</summary>
9v.
</details>

## Key terms

* **Eigenvector, eigenvalue:** a direction only stretched, and by how much.
* **Trace:** the sum of the diagonal.
* **Power iteration:** finding the dominant eigenvector by repeated multiplication.
