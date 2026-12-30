The **singular value decomposition** says that every matrix, of any shape, is a rotation, then a stretch along perpendicular axes, then another rotation: A = UΣVᵀ. It is the most informative single thing you can compute about a matrix.

**You need:** [[Eigenvalues and Eigenvectors]], [[Orthogonality and Projection]] and [[Rank and Null Space]].

## Circles become ellipses

![A unit circle with two perpendicular directions on the left, and on the right the ellipse it becomes, whose axes are those directions stretched.](_figures/svd.svg)

There are perpendicular input directions (columns of V) that land on perpendicular output directions (columns of U), stretched by the **singular values** σ, listed from largest to smallest.

## Three simple moves

However complicated a matrix looks, it only turns, stretches along perpendicular axes, and turns again. All the unevenness is in the stretch, which is why the singular values say so much.

## Why it exists

AᵀA is symmetric, so it has orthogonal eigenvectors vᵢ with eigenvalues λᵢ ≥ 0. Set σᵢ = √λᵢ and uᵢ = Avᵢ/σᵢ for non-zero σᵢ. Then uᵢ · uⱼ = vᵢᵀAᵀAvⱼ/(σᵢσⱼ) = 0 for i ≠ j, so the outputs are orthogonal too.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0], [0.0, 1.0]])
U, s, Vt = np.linalg.svd(A, full_matrices=False)
print("singular values:", np.round(s, 4))
print("sqrt of eigenvalues of A'A:", np.round(np.sqrt(np.linalg.eigvalsh(A.T @ A))[::-1], 4))
print(np.allclose(U @ np.diag(s) @ Vt, A))
```

```output
singular values: [3.6586 1.617 ]
sqrt of eigenvalues of A'A: [3.6586 1.617 ]
True
```

## One by hand

```python
import numpy as np
M = np.array([[3.0, 0.0], [4.0, 5.0]])
values, V = np.linalg.eigh(M.T @ M)                  # step 1: eigenvectors of M'M
values, V = values[::-1], V[:, ::-1]                 # largest first
V = V * np.sign(V[0])                                # fix the arbitrary sign
sigma = np.sqrt(values)                              # step 2: the stretches
U_ = M @ V / sigma                                   # step 3: where each direction lands
print("M'M ="); print(M.T @ M)
print("eigenvalues", values, " singular values", np.round(sigma, 4))
print("inputs  V:"); print(np.round(V, 4))
print("outputs U:"); print(np.round(U_, 4))
print("outputs perpendicular:", bool(abs(U_[:, 0] @ U_[:, 1]) < 1e-9))
```

```output
M'M =
[[25. 20.]
 [20. 25.]]
eigenvalues [45.  5.]  singular values [6.7082 2.2361]
inputs  V:
[[ 0.7071  0.7071]
 [ 0.7071 -0.7071]]
outputs U:
[[ 0.3162  0.9487]
 [ 0.9487 -0.3162]]
outputs perpendicular: True
```

M′M is [[25, 20], [20, 25]], with eigenvalues 45 and 5 along the two diagonals. So the input direction (1, 1)/√2 is stretched by √45 ≈ 6.71 and (1, −1)/√2 by √5 ≈ 2.24. Neither diagonal entry of M, 3 or 5, shows that the largest stretch is 6.71. The product of the stretches, 15, is the determinant.

## What it tells you

| Question | Answer from the SVD |
| --- | --- |
| Rank | number of non-zero singular values |
| Largest stretch | σ₁ |
| Condition number | σ₁ / σ smallest |
| Null space | the v's whose σ is zero |
| Best simple approximation | keep the largest few σ |

The last two rows lead to the two lessons here: [[Principal Component Analysis]] applies the SVD to data, and [[Low-Rank Approximation and Matrix Factorisation]] uses it to compress and to fill gaps.

## Practise

<details><summary>What are the singular values of a rotation matrix?</summary>
All 1: it stretches nothing.
</details>

## Key terms

* **Singular value:** a stretch factor along a principal axis.
* **SVD:** A = UΣVᵀ with orthogonal U and V.
