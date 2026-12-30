**t-SNE** (van der Maaten and Hinton, 2008) and **UMAP** (McInnes and others, 2018) draw high-dimensional data in two dimensions, trying to keep **neighbours** together. They make striking pictures that are easy to misread.

**You need:** [[Dimensionality Reduction in Practice]].

## The idea

Turn distances into neighbour probabilities in the original space, do the same for points in the plane, and move the points until the two agree. t-SNE uses a heavy-tailed distribution in the plane so that moderately distant points can sit far apart.

## What you may and may not read

| In the picture | Trust it? |
| --- | --- |
| points close together are similar | mostly |
| size of a cluster | **no** |
| distance between clusters | **no** |
| number of visible clumps | only if it persists across settings |

Wattenberg, Viégas and Johnson's [How to Use t-SNE Effectively](https://distill.pub/2016/misread-tsne/) shows each trap with interactive examples.

## Why distortion is unavoidable

In the plane, at most three points can be equally far from one another. In 100 dimensions, 101 can. Something must give.

```python
import numpy as np
simplex = np.eye(5)                                   # five points, all equally far apart
d = np.linalg.norm(simplex[:, None] - simplex[None], axis=2)
Xc = simplex - simplex.mean(axis=0)
_, _, Vt = np.linalg.svd(Xc)
flat = Xc @ Vt[:2].T
f = np.linalg.norm(flat[:, None] - flat[None], axis=2)
pairs = np.triu_indices(5, 1)
print("original distances:", sorted(set(np.round(d[pairs], 2).tolist())))
print("in the plane, from", round(float(f[pairs].min()), 2), "to", round(float(f[pairs].max()), 2))
```

```output
original distances: [1.41]
in the plane, from 0.45 to 1.34
```

## A flat map of a round world

Any flat map of the globe stretches something. These methods choose to keep near things near and let large distances go wrong.

## Good habits

Try several values of perplexity (t-SNE) or neighbours (UMAP) and several seeds. Never cluster or measure on the picture alone; check claims in the original space.

```python no-run
import umap
embedding = umap.UMAP(n_neighbors=15, min_dist=0.1, random_state=0).fit_transform(X)
```

## Practise

<details><summary>Two clumps are far apart in a t-SNE plot. Are they very different?</summary>
Not necessarily: between-cluster distance is unreliable.
</details>

## Key terms

* **Embedding:** the positions assigned in the low-dimensional space.
* **Perplexity:** roughly the number of neighbours each point considers.
