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
