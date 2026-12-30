One attention computation gives one way of looking. **Multi-head attention** runs several in parallel on smaller projections and combines the results.

**You need:** [[Self-Attention from Scratch]] and [[Matrix Multiplication]].

## Why more than one

A word may need its subject, its adjective and the previous word at the same time. One set of weights must blend these into one average. Several heads can each look somewhere different, and W_O combines what they found.

## Split, attend, join

With model width d and h heads, each head works in d/h dimensions. Their outputs are concatenated and mixed by one more matrix W_O.

```python
import numpy as np
rng = np.random.default_rng(0)

def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def multi_head(X, Wq, Wk, Wv, Wo, heads):
    n, d = X.shape
    split = lambda M: M.reshape(n, heads, d // heads).swapaxes(0, 1)     # (heads, n, d/heads)
    Q, K, V = split(X @ Wq), split(X @ Wk), split(X @ Wv)
    A = softmax(Q @ K.swapaxes(1, 2) / np.sqrt(d // heads))
    joined = (A @ V).swapaxes(0, 1).reshape(n, d)
    return joined @ Wo, A

n, d = 5, 64
X = rng.normal(size=(n, d))
W = [rng.normal(0, d ** -0.5, (d, d)) for _ in range(4)]
out, A = multi_head(X, *W, heads=8)
print("output", out.shape, " attention", A.shape)
for heads in (1, 8, 64):
    print(f"{heads:2} heads: {4 * d * d} parameters, {heads} attention maps")
```

```output
output (5, 64)  attention (8, 5, 5)
 1 heads: 16384 parameters, 1 attention maps
 8 heads: 16384 parameters, 8 attention maps
64 heads: 16384 parameters, 64 attention maps
```

The number of heads does not change the parameter count: the same width is divided differently.

## What heads learn

Studies of trained models find heads that follow grammatical links, attend to the previous token, or copy a pattern seen earlier (**induction heads**, [Olsson and others, 2022](https://arxiv.org/abs/2209.11895)). Many heads are redundant and can be removed with little loss ([Voita and others, 2019](https://arxiv.org/abs/1905.09418)). An attention map is not by itself an explanation of a model's decision.

## Choosing h

Typical widths per head are 64 or 128: a 512-wide model with 8 heads, a 4096-wide one with 32. Cheaper variants that share keys and values are covered in [[Transformers]].

## Practise

<details><summary>d = 768 with 12 heads: width per head?</summary>
64.
</details>

## Key terms

* **Head:** one attention computation with its own projections.
