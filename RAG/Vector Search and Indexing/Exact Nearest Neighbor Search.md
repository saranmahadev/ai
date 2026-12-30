The simplest search compares the question with **every** stored vector. It is always right, and its cost grows with the collection.

**You need:** [[Bi-Encoders and Dense Embeddings]].

## The whole algorithm

```python
import numpy as np
rng = np.random.default_rng(0)
centres = rng.normal(size=(200, 32))
X = centres[rng.integers(200, size=20_000)] + 0.7 * rng.normal(size=(20_000, 32))
Q = centres[rng.integers(200, size=100)] + 0.7 * rng.normal(size=(100, 32))
X /= np.linalg.norm(X, axis=1, keepdims=True)
Q /= np.linalg.norm(Q, axis=1, keepdims=True)
truth = [set(np.argsort(-X @ q)[:10]) for q in Q]                   # exact top 10

q = Q[0]
top = np.argsort(-X @ q)[:3]
print("top 3:", top.tolist(), (X[top] @ q).round(3).tolist())
```

```output
top 3: [4937, 1962, 1918] [0.786, 0.768, 0.757]
```

## Why start here

Exact search has no index to build, nothing to tune and no misses. It is also the **yardstick**: every faster method is judged by how much of this answer it recovers. Build it first, even if you will replace it.

## The cost

```python
d = 768
for n in (10_000, 1_000_000, 100_000_000):
    ops = 2 * n * d
    print(f"{n:>11,} vectors: {ops / 1e9:7.2f} billion operations, {n * d * 4 / 1e9:6.1f} GB, about {ops / 1e11 * 1000:6.0f} ms at 100 billion/s")
```

```output
     10,000 vectors:    0.02 billion operations,    0.0 GB, about      0 ms at 100 billion/s
  1,000,000 vectors:    1.54 billion operations,    3.1 GB, about     15 ms at 100 billion/s
100,000,000 vectors:  153.60 billion operations,  307.2 GB, about   1536 ms at 100 billion/s
```

Up to hundreds of thousands of vectors, exact search is often **fine**, especially on a GPU, and there is nothing to tune. Beyond that, use an approximate index.

```bench
id: exact-nn-cost
title: Cost of comparing everything
fallback: Change collection size and dimension and see the work per query.
```

## Reading the costs

Work grows in a straight line with the collection and with the vector length: ten times the passages means ten times the operations and memory. At a million vectors the estimate is 15 ms, usually less than the model call that follows. At a hundred million it is 1.5 s and 307 GB for one question, which is where approximate indexes earn their keep. These are estimates of arithmetic only; reading that much data from memory can be the slower part.

## Recall

An approximate index is judged against exact search: **recall@10** is the share of the true ten nearest that it returns.

## Practise

<details><summary>Why keep exact search around even if you use an index?</summary>
It gives the ground truth for measuring the index's recall.
</details>

## Key terms

* **Recall@k:** the fraction of the true k nearest that were found.
