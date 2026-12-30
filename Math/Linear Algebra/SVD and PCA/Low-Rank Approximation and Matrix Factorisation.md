Much large data is close to **low rank**: a few patterns explain most of it. Writing a matrix as the product of two thin ones compresses it, and can even fill in missing entries.

**You need:** [[SVD and PCA]] and [[Rank and Null Space]].

## The best rank-k matrix

Keep the k largest singular values and their directions. The **Eckart–Young theorem** (1936) says no other matrix of rank k is closer to the original in the sum of squared differences.

```python
import numpy as np
rng = np.random.default_rng(1)
true = rng.normal(size=(60, 3)) @ rng.normal(size=(3, 40))     # rank 3 ...
noisy = true + 0.1 * rng.normal(size=true.shape)               # ... plus noise
U, s, Vt = np.linalg.svd(noisy, full_matrices=False)

print(np.round(s[:6], 1))
for k in (1, 2, 3, 10):
    approx = U[:, :k] * s[:k] @ Vt[:k]
    print(f"k={k:2}  numbers kept {k * (60 + 40):4}  error vs noisy {np.linalg.norm(approx - noisy):6.2f}  vs truth {np.linalg.norm(approx - true):6.2f}")
```

```output
[55.3 37.8 32.3  1.3  1.3  1.2]
k= 1  numbers kept  100  error vs noisy  49.96  vs truth  49.84
k= 2  numbers kept  200  error vs noisy  32.68  vs truth  32.49
k= 3  numbers kept  300  error vs noisy   4.66  vs truth   1.60
k=10  numbers kept 1000  error vs noisy   3.47  vs truth   3.51
```

Three large singular values stand out. Beyond k = 3 the error against the noisy data keeps falling while the error against the truth **rises**: the extra directions are fitting noise.

## Why a few patterns are enough

People's film ratings are not independent: tastes for action or romance explain many at once. Two or three such hidden tastes per person and per film can rebuild most of the table.

## Filling in the gaps

A table of users by films has most cells empty, so the SVD cannot be applied directly. Instead, look for short vectors p for each user and q for each item with p · q close to the **known** ratings. Alternate: fix one side, and the other is a least-squares problem.

```python
R = np.array([[5, 4, 0, 1], [4, 0, 1, 1], [1, 1, 5, 4], [0, 1, 4, 5], [5, 5, 1, 0]], dtype=float)
known = R > 0
k, lam = 2, 0.1
P, Q = rng.normal(size=(5, k)), rng.normal(size=(4, k))

def update(fixed, ratings, mask):
    return np.array([np.linalg.solve(fixed[m].T @ fixed[m] + lam * np.eye(k), fixed[m].T @ r[m])
                     for r, m in zip(ratings, mask)])

for _ in range(30):
    P = update(Q, R, known)
    Q = update(P, R.T, known.T)
print(np.round(P @ Q.T, 1))
```

```output
[[4.7 4.3 1.  1. ]
 [3.9 3.5 1.  1. ]
 [1.  1.  4.5 4.5]
 [1.  1.  4.5 4.5]
 [5.2 4.7 1.  1. ]]
```

The known ratings are reproduced closely and the zeros have become predictions. Methods of this family became well known through the Netflix Prize.

## In large models

A weight update to a big model can be constrained to be low rank: train two thin matrices B and A and add BA to the frozen weights. This is **LoRA** (Hu and others, 2021).

```python
d, r = 4096, 8
print(f"full update {d * d:,} numbers, rank-{r} update {2 * d * r:,}")
```

```output
full update 16,777,216 numbers, rank-8 update 65,536
```

## Sources

* Carl Eckart and Gale Young, "The approximation of one matrix by another of lower rank", *Psychometrika*, 1936.
* Yehuda Koren, Robert Bell and Chris Volinsky, "Matrix Factorization Techniques for Recommender Systems", *IEEE Computer*, 2009.
* Edward Hu and others, [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685), 2021.

## Practise

<details><summary>How many numbers store a rank-5 approximation of a 1,000 × 2,000 matrix as two factors?</summary>
5 × 3,000 = 15,000, against 2,000,000.
</details>

## Key terms

* **Low-rank approximation:** the closest matrix with few independent directions.
* **Matrix factorisation:** writing a matrix as a product of smaller ones.
