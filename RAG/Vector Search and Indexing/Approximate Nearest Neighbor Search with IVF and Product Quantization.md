**IVF** searches only the nearest clusters. **Product quantization** stores each vector in a few bytes.

**You need:** [[Exact Nearest Neighbor Search]] and [[Embedding Quantization for Retrieval]].

## Two separate savings

IVF reduces **how many** vectors are compared. Product quantization reduces **how much** each one costs to store and compare. They can be used alone or together.

IVF groups the vectors with k-means beforehand. A query is first compared with the group centres, then only with the members of the `nprobe` nearest groups.

## IVF: cluster, then look in a few

```python
import numpy as np
rng = np.random.default_rng(0)
centres = rng.normal(size=(200, 32))
X = centres[rng.integers(200, size=20_000)] + 1.5 * rng.normal(size=(20_000, 32))
Q = centres[rng.integers(200, size=100)] + 1.5 * rng.normal(size=(100, 32))
X /= np.linalg.norm(X, axis=1, keepdims=True)
Q /= np.linalg.norm(Q, axis=1, keepdims=True)
truth = [set(np.argsort(-X @ q)[:10]) for q in Q]                   # exact top 10

centroids = X[rng.choice(len(X), 140, replace=False)]
for _ in range(10):                                                   # k-means
    assign = np.argmax(X @ centroids.T, 1)
    for c in range(len(centroids)):
        if (assign == c).any():
            m = X[assign == c].mean(0)
            centroids[c] = m / np.linalg.norm(m)
assign = np.argmax(X @ centroids.T, 1)

print("nprobe  recall@10  vectors compared")
for nprobe in (1, 2, 5, 10, 20):
    recalls, compared = [], []
    for q, t in zip(Q, truth):
        near = np.argsort(-centroids @ q)[:nprobe]
        ids = np.flatnonzero(np.isin(assign, near))
        found = ids[np.argsort(-X[ids] @ q)[:10]]
        recalls.append(len(t & set(found)) / 10)
        compared.append(len(ids) + len(centroids))
    print(f"{nprobe:6}  {np.mean(recalls):9.0%}  {np.mean(compared):10.0f}")
```

```output
nprobe  recall@10  vectors compared
     1        34%         292
     2        45%         433
     5        60%         858
    10        73%        1570
    20        86%        3013
```

```bench
id: ivf-cluster-search
title: Probe more clusters
fallback: Change the number of clusters searched and see recall and work.
```

## Why recall is low with one probe

A query near the border between clusters has neighbours on both sides. Probing one cluster finds only those on its side. Each extra probe recovers some: 34% with one, 86% with twenty, at about ten times the comparisons. How steeply recall rises depends on how well the data clusters.

## Product quantization

Split each vector into pieces, and replace each piece with the number of its nearest of 256 learned patterns: one byte per piece.

```python
d, pieces = 768, 96
print(f"original {d * 4} bytes, product-quantized {pieces} bytes: {d * 4 / pieces:.0f}× smaller")
```

```output
original 3072 bytes, product-quantized 96 bytes: 32× smaller
```

Distances come from small lookup tables, so scanning is fast, but approximate: rescore the shortlist with full vectors. [Jégou and others (2011)](https://inria.hal.science/inria-00514462) introduced it; [FAISS](https://arxiv.org/abs/2401.08281) implements IVF, PQ and HNSW.

```python no-run
import faiss
index = faiss.index_factory(768, "IVF4096,PQ96", faiss.METRIC_INNER_PRODUCT)
index.train(sample); index.add(vectors); index.nprobe = 16
scores, ids = index.search(queries, 10)
```

## How the compression works

A 768-number vector (3,072 bytes) is cut into 96 pieces of 8 numbers. For each position, 256 typical pieces are learned, and each piece is replaced by the number of its closest one: 96 bytes. At query time, the distance from the query's piece to each of the 256 patterns is computed once, and scoring a stored vector becomes 96 table lookups added together. The vector is only approximately remembered, hence the rescoring.

## Practise

<details><summary>Why can IVF miss a true neighbour?</summary>
It may sit just across a cluster border, in a cluster that was not probed.
</details>

## Key terms

* **nprobe:** the number of clusters searched.
