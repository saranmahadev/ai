Many columns that move together hold less information than their number suggests. **PCA** finds a few directions that keep most of it.

**You need:** [[SVD and PCA]], [[The Curse of Dimensionality]] and [[Covariance and Correlation]].

## PCA by SVD

Centre the data and take its singular value decomposition. The right singular vectors are the directions; the squared singular values are proportional to the variance along each.

Here 50 columns are built from 3 hidden factors plus noise.

```python
import numpy as np
rng = np.random.default_rng(0)
hidden = rng.normal(size=(500, 3)) * [5, 3, 2]
X = hidden @ rng.normal(size=(3, 50)) + rng.normal(0, 1, (500, 50))

Xc = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
share = s ** 2 / np.sum(s ** 2)
print("first five shares:", np.round(share[:5], 3))
for k in (1, 3, 10):
    back = (Xc @ Vt[:k].T) @ Vt[:k]
    print(f"{k:2} components keep {share[:k].sum():.3f}   reconstruction RMSE {np.sqrt(np.mean((Xc - back) ** 2)):.2f}")
```

```output
first five shares: [0.571 0.255 0.146 0.001 0.001]
 1 components keep 0.571   reconstruction RMSE 3.77
 3 components keep 0.972   reconstruction RMSE 0.96
10 components keep 0.978   reconstruction RMSE 0.85
```

The sharp drop after three reveals the hidden factors.

```bench
id: pca-variance
title: How many components?
fallback: Add components and watch the variance kept and the reconstruction.
```

## Reading the shares

Three components keep 97% of the variance and ten only 98%. The extra seven are mostly noise, which is how you know three factors built the data.

## Practice

* **Scale first** when units differ, or the largest numbers win.
* Fit on training data only.
* Components are mixtures of columns and may be hard to name.
* Variance is not relevance: the direction that predicts your label may have small spread.

For pictures of high-dimensional data, see [[t-SNE and UMAP]].

## Practise

<details><summary>Can PCA unroll a spiral?</summary>
No: it only rotates and drops directions.
</details>

## Key terms

* **Principal component:** a direction of greatest remaining variance.
