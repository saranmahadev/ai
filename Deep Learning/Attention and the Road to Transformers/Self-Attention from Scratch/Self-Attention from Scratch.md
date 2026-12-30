In **self-attention** every position of a sequence attends to every position of the same sequence. Each output is a mixture of information gathered from the whole input, computed all at once.

**You need:** [[Attention as Dot Products]] and [[Encoder-Decoder Architectures with Attention]].

## The library picture

You bring a question (the query) to a shelf where each book has a label (its key) and contents (its value). You compare your question with every label, and take away a blend of contents weighted by how well the labels matched. Here every word is at once a reader and a book.

## Three roles from one input

Each token vector x is mapped by three learned matrices:

$$Q = XW_Q,\qquad K = XW_K,\qquad V = XW_V$$

$$\mathrm{out} = \mathrm{softmax}\!\left(\frac{QK^{\mathsf T}}{\sqrt{d_k}}\right)V$$

The query says what a position is looking for, the key what it offers, the value what it hands over. Separate matrices let these differ, so that "it" can look for a noun without offering to be one.

## Every step, with shapes

```python
import numpy as np
rng = np.random.default_rng(0)

def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

n, d, dk = 4, 8, 3
X = rng.normal(size=(n, d))                              # 4 tokens
Wq, Wk, Wv = (rng.normal(0, 0.5, (d, dk)) for _ in range(3))
Q, K, V = X @ Wq, X @ Wk, X @ Wv
scores = Q @ K.T / np.sqrt(dk)
A = softmax(scores)
out = A @ V
print("Q", Q.shape, " scores", scores.shape, " out", out.shape)
print(np.round(A, 2))
print("rows sum to", A.sum(axis=1).round(6).tolist())
```

```output
Q (4, 3)  scores (4, 4)  out (4, 3)
[[0.78 0.02 0.12 0.08]
 [0.   0.66 0.01 0.33]
 [0.33 0.1  0.57 0.  ]
 [0.02 0.6  0.09 0.28]]
rows sum to [1.0, 1.0, 1.0, 1.0]
```

Row i shows where token i looks.

## Reading the weight table

Token 1 keeps 0.78 of its weight on itself. Token 4 puts 0.6 on token 2 and only 0.28 on itself, so its output is mostly token 2's value. These weights come from random matrices here; training is what makes them point somewhere useful.

## Follow one by hand

To see every number for a three-word sentence, including two mistakes that run without errors, work through [[Self-Attention by Hand]].

## Why divide by √d

A dot product of two random d-dimensional vectors has variance d. Large scores push the softmax to a single winner, where its gradient is nearly zero.

```python
for d in (4, 64, 1024):
    q, keys = rng.normal(size=(2000, d)), rng.normal(size=(2000, 16, d))
    s = np.einsum("bd,bkd->bk", q, keys)
    print(f"d={d:4}: score spread {s.std():5.1f}   largest weight {softmax(s).max(1).mean():.2f}"
          f"   after scaling {softmax(s / np.sqrt(d)).max(1).mean():.2f}")
```

```output
d=   4: score spread   2.0   largest weight 0.43   after scaling 0.24
d=  64: score spread   8.0   largest weight 0.84   after scaling 0.24
d=1024: score spread  32.0   largest weight 0.96   after scaling 0.25
```

## Reading the spreads

The score spread grows as √d: 2, 8, 32. Unscaled, the largest softmax weight climbs to 0.96 at d = 1024, so each token attends to one other and gradients almost vanish. Scaling holds it near 0.25 whatever the size.

## Masking the future

A language model predicting the next token must not see it. Set the scores above the diagonal to −∞ before the softmax.

![A four by four grid: each row may look at itself and earlier positions only.](_figures/causal-mask.svg)

```python
mask = np.triu(np.ones((n, n), dtype=bool), k=1)
causal = softmax(np.where(mask, -np.inf, scores))
print(np.round(causal, 2))

changed = X.copy(); changed[3] += 10                     # change only the last token
A2 = softmax(np.where(mask, -np.inf, (changed @ Wq) @ (changed @ Wk).T / np.sqrt(dk)))
print("earlier outputs unchanged:", np.allclose((A2 @ (changed @ Wv))[:3], (causal @ V)[:3]))
```

```output
[[1.   0.   0.   0.  ]
 [0.   1.   0.   0.  ]
 [0.33 0.1  0.57 0.  ]
 [0.02 0.6  0.09 0.28]]
earlier outputs unchanged: True
```

## What it cannot do yet

* It ignores order: [[Positional Encoding]].
* One head asks one kind of question: [[Multi-Head Attention]].
* It only mixes. A feed-forward layer must do the processing: [[Building and Training a Small GPT]].

Source: Vaswani and others, [Attention Is All You Need](https://arxiv.org/abs/1706.03762) (2017).

## Practise

<details><summary>What shape is the attention matrix for 100 tokens?</summary>
100 × 100.
</details>

<details><summary>Why set masked scores to minus infinity rather than zeroing the weights after?</summary>
So the remaining weights still sum to 1.
</details>

## Key terms

* **Self-attention:** attention of a sequence over itself.
* **Causal mask:** forbids looking at later positions.
