A million 1,024-number vectors in 32-bit take 4 GB. Storing fewer bits per number saves memory and speeds search, at some loss of accuracy.

**You need:** [[Bi-Encoders and Dense Embeddings]].

## What is being traded

A search compares the question's vector with many stored ones. Fewer bits per number means less memory and faster comparisons. **int8** stores each value as one of 256 levels. **Binary** keeps only the sign, one bit, and similarity becomes a count of matching bits, which processors do very fast.

## Measure the loss

```python
import numpy as np
rng = np.random.default_rng(0)
centres = rng.normal(size=(100, 256))
X = centres[rng.integers(100, size=20_000)] + rng.normal(size=(20_000, 256))
Q = X[:200] + rng.normal(0, 0.5, (200, 256))
norm = lambda M: M / np.linalg.norm(M, axis=1, keepdims=True)
X, Q = norm(X), norm(Q)
truth = np.argsort(-Q @ X.T, 1)[:, :10]

scale = np.abs(X).max() / 127
int8 = np.round(X / scale).astype(np.int8)
bits = np.sign(X)

def recall(candidates):
    return np.mean([len(set(a) & set(b)) / 10 for a, b in zip(truth, candidates)])

def rescored(shortlist_size):
    short = np.argsort(-Q @ bits.T, 1)[:, :shortlist_size]
    return [s[np.argsort(-X[s] @ q)[:10]] for s, q in zip(short, Q)]

print(f"float32   {X.shape[1] * 4:5} bytes  recall 100%")
print(f"int8      {X.shape[1]:5} bytes  recall {recall(np.argsort(-Q @ int8.astype(np.float32).T, 1)[:, :10]):.0%}")
print(f"binary    {X.shape[1] // 8:5} bytes  recall {recall(np.argsort(-Q @ bits.T, 1)[:, :10]):.0%}")
print(f"binary, then rescore 100 with full vectors  recall {recall(rescored(100)):.0%}")
```

```output
float32    1024 bytes  recall 100%
int8        256 bytes  recall 98%
binary       32 bytes  recall 43%
binary, then rescore 100 with full vectors  recall 97%
```

The pattern that works: **search cheaply, rescore the shortlist precisely**. Results depend on the model; some are trained to survive it, and to be **truncated** ([Matryoshka embeddings](https://arxiv.org/abs/2205.13147)).

## Reading the results

int8 is a quarter of the size and keeps 98% of the true top ten: an easy win. Binary is 32 times smaller and alone finds only 43%, too poor to use. As a **shortlist** of 100, rescored with the full vectors, it recovers 97%: binary is bad at ordering close neighbours but good at not losing them. The shortlist length is the dial: longer means higher recall and more rescoring work.

## Practise

<details><summary>If full vectors are kept for rescoring, what has been saved?</summary>
Working memory and search time: full vectors can live on disk and only 100 are read.
</details>

## Key terms

* **Rescoring:** recomputing exact scores for a shortlist.
