**Attention** lets each item gather information from others, weighting them by relevance. It is dot products, a softmax and a weighted average.

**You need:** [[Dot Product]], [[Softmax and Cross-Entropy in Practice]], [[Expectation]] and [[Matrix Multiplication]].

## Query, key, value

Each item offers a **key** (what I contain) and a **value** (what I pass on). The item doing the looking has a **query** (what I want).

![A query is compared with three keys, giving weights that mix the three values into one output.](_figures/attention.svg)

$$\mathrm{Attention}(Q,K,V) = \mathrm{softmax}\!\left(\frac{QK^{\mathsf T}}{\sqrt d}\right)V$$

## One query

```python
import numpy as np
def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

q = np.array([1.0, 0.0])
K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
V = K
scores = K @ q / np.sqrt(2)
w = softmax(scores)
print(np.round(scores, 3), np.round(w, 3), np.round(w @ V, 3))
```

```output
[0.707 0.    0.707] [0.401 0.198 0.401] [0.802 0.599]
```

## Reading one query

The scores 0.707, 0 and 0.707 become weights 0.40, 0.20 and 0.40: even the unrelated item gets some weight, since softmax never gives zero. The output leans towards the values of the two matching keys.

## All queries at once

```python
def attention(Q, K, V):
    W = softmax(Q @ K.T / np.sqrt(K.shape[-1]))
    return W @ V, W

X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])     # three items attend to each other
out, W = attention(X, X, X)
print(np.round(W, 3))
print(W.shape, out.shape)
```

```output
[[0.401 0.198 0.401]
 [0.198 0.401 0.401]
 [0.248 0.248 0.503]]
(3, 3) (3, 2)
```

Row i of W says where item i looks. Each row adds to 1. In a real model Q, K and V are XW_Q, XW_K and XW_V, with learned matrices.

## Why divide by √d

A dot product of two random d-vectors has standard deviation about √d. Unscaled, the softmax would become nearly one-hot, and its gradient tiny.

```python
rng = np.random.default_rng(0)
for d in (4, 64, 1024):
    Q = rng.normal(size=(2000, d))
    K = rng.normal(size=(2000, 10, d))
    S = np.einsum("nd,nkd->nk", Q, K)              # 2000 queries, 10 keys each
    raw, scaled = softmax(S).max(axis=1).mean(), softmax(S / np.sqrt(d)).max(axis=1).mean()
    print(f"d={d:5}  spread of scores {S.std():5.1f}   average top weight: raw {raw:.2f}  scaled {scaled:.2f}")
```

```output
d=    4  spread of scores   2.0   average top weight: raw 0.50  scaled 0.30
d=   64  spread of scores   7.9   average top weight: raw 0.87  scaled 0.32
d= 1024  spread of scores  31.9   average top weight: raw 0.96  scaled 0.32
```

```bench
id: attention-heatmap
title: A query attends to five keys
fallback: Turn and lengthen a query and watch its attention weights over five keys.
```

**Try this**

1. Rotate the query.
2. Lengthen it and watch attention sharpen.

## Cost

n items make n² scores. Doubling the text quadruples that work.

## Where it leads

[[Transformers]] stack this with several heads, position information and masks. Attention weights show where information was read from, not a full explanation of why the model answered as it did.

## Practise

<details><summary>If all scores are equal, what is the output?</summary>
The plain average of the values.
</details>

## Key terms

* **Attention weights:** the softmax of query–key scores.
