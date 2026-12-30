Give a Hopfield network a sharper energy function and continuous states, and it can store far more. Its update rule then has exactly the form of **attention**.

**You need:** [[Content-Addressable Memory and Capacity]] and [[Encoder-Decoder Architectures with Attention|Attention]].

## From a vote to a lookup

The classical network blends all memories into one weight matrix. The modern one keeps each memory separate, compares the query with every one, and returns a weighted average that leans strongly towards the best match.

## The update

With stored patterns as the columns of X and a query ξ:

$$\xi' = X\,\mathrm{softmax}(\beta X^\top \xi)$$

Compare the attention formula softmax(QKᵀ/√d)V: the query is ξ, the keys and values are the stored patterns, and β plays the role of 1/√d. [Ramsauer and others (2020)](https://arxiv.org/abs/2008.02217) made the connection.

```python
import numpy as np
rng = np.random.default_rng(0)
N, P = 64, 40                                   # far beyond the classical 0.138 × 64 ≈ 9
patterns = rng.choice([-1.0, 1.0], (P, N))

def classical(q):
    W = patterns.T @ patterns / N
    np.fill_diagonal(W, 0)
    for _ in range(10):
        q = np.where(W @ q >= 0, 1.0, -1.0)
    return q

def modern(q, beta):
    s = beta * patterns @ q
    a = np.exp(s - s.max())
    a /= a.sum()
    return a @ patterns                          # attention over the memories

def recalled(f):
    right = 0
    for p in patterns:
        noisy = p * np.where(rng.random(N) < 0.15, -1, 1)
        right += np.array_equal(np.sign(f(noisy)), p)
    return right / P

print(f"classical Hopfield:        {recalled(classical):.0%} of {P} memories recalled exactly")
for beta in (0.01, 0.1, 1.0):
    print(f"modern, beta = {beta:4}:       {recalled(lambda q: modern(q, beta)):.0%}")
```

```output
classical Hopfield:        0% of 40 memories recalled exactly
modern, beta = 0.01:       0%
modern, beta =  0.1:       98%
modern, beta =  1.0:       100%
```

With small β the output is a blur of many memories; with large β it snaps to one.

```bench
id: modern-hopfield
title: From blur to recall
fallback: Change the inverse temperature and watch retrieval move from an average to a single memory.
```

## Reading the β values

With 40 memories the classical network recalls none exactly: it is far over capacity. The softmax version at β = 0.01 also gets none, because its weights are nearly equal and the answer is the average of everything. At 0.1 it recalls 98% and at 1.0 all. β controls how decisively it commits to one memory.

## What the link does and does not say

The mathematics of one attention step matches one retrieval step. It does not mean a Transformer is trained as, or behaves as, a memory network: its queries, keys and values are learned projections, stacked many times. See [[Self-Attention from Scratch]].

## Practise

<details><summary>Why does recall improve with larger β?</summary>
The softmax concentrates on the single closest memory instead of averaging.
</details>

## Key terms

* **Inverse temperature β:** how sharply the softmax selects.
